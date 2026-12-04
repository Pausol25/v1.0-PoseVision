"""Servidor web local para procesar la cámara de un teléfono con PoseVision."""

from __future__ import annotations

import argparse
import json
import socket
import ssl
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

import cv2
import mediapipe as mp

from ..vision.pose.mediapipe_pose import MediaPipePose


STATIC_DIR = Path(__file__).parent / "static"
MAX_IMAGE_BYTES = 8 * 1024 * 1024


class PoseProcessor:
    """Procesa una imagen cada vez; MediaPipe no se comparte entre peticiones."""

    def __init__(self) -> None:
        self.detector = MediaPipePose()
        self.lock = Lock()

    def analyze(self, image_bytes: bytes) -> tuple[bytes, bool]:
        image_array = __import__("numpy").frombuffer(image_bytes, dtype="uint8")
        frame = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
        if frame is None:
            raise ValueError("La imagen recibida no es válida.")

        with self.lock:
            landmarks = self.detector.detect(frame)
            if landmarks is not None:
                mp.solutions.drawing_utils.draw_landmarks(
                    frame,
                    landmarks,
                    mp.solutions.pose.POSE_CONNECTIONS,
                    mp.solutions.drawing_styles.get_default_pose_landmarks_style(),
                )

        encoded, result = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
        if not encoded:
            raise ValueError("No se pudo codificar la imagen procesada.")
        return result.tobytes(), landmarks is not None

    def close(self) -> None:
        self.detector.close()
        


class PoseVisionHandler(SimpleHTTPRequestHandler):
    processor: PoseProcessor

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self) -> None:  # noqa: N802 - API inherited from the standard library
        if self.path == "/health":
            self._send_json(HTTPStatus.OK, {"status": "ok"})
            return
        super().do_GET()

    def do_POST(self) -> None:  # noqa: N802 - API inherited from the standard library
        if self.path != "/api/analyze":
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if not 0 < length <= MAX_IMAGE_BYTES:
            self._send_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": "Imagen demasiado grande o vacía."})
            return

        try:
            processed, pose_detected = self.processor.analyze(self.rfile.read(length))
        except ValueError as error:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(error)})
            return
        except cv2.error:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "No se pudo procesar la imagen."})
            return

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "image/jpeg")
        self.send_header("Content-Length", str(len(processed)))
        self.send_header("X-Pose-Detected", str(pose_detected).lower())
        self.end_headers()
        self.wfile.write(processed)

    def _send_json(self, status: HTTPStatus, payload: dict[str, str]) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        # Evita llenar la consola con una línea por fotograma.
        if self.path != "/api/analyze":
            super().log_message(format, *args)


def local_addresses() -> list[str]:
    """Devuelve direcciones LAN probables, sin depender de Internet."""
    addresses: set[str] = set()
    try:
        addresses.update(socket.gethostbyname_ex(socket.gethostname())[2])
    except socket.gaierror:
        pass
    return sorted(address for address in addresses if not address.startswith("127."))


def create_server(host: str, port: int) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), PoseVisionHandler)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="0.0.0.0", help="Interfaz donde escuchar (por defecto: todas).")
    parser.add_argument("--port", type=int, default=8000, help="Puerto web (por defecto: 8000).")
    parser.add_argument("--certfile", help="Certificado PEM para servir por HTTPS.")
    parser.add_argument("--keyfile", help="Clave PEM para servir por HTTPS.")
    return parser.parse_args()


def run() -> None:
    args = parse_args()
    if bool(args.certfile) != bool(args.keyfile):
        raise SystemExit("Indica --certfile y --keyfile juntos para usar HTTPS.")

    processor = PoseProcessor()
    PoseVisionHandler.processor = processor
    server = create_server(args.host, args.port)
    protocol = "http"
    if args.certfile:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(args.certfile, args.keyfile)
        server.socket = context.wrap_socket(server.socket, server_side=True)
        protocol = "https"

    print("PoseVision web iniciado. Abre una de estas direcciones desde el móvil:")
    for address in local_addresses():
        print(f"  {protocol}://{address}:{args.port}")
    print(f"  {protocol}://localhost:{args.port} (solo este PC)")
    print("Pulsa Ctrl+C para detenerlo.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        processor.close()


if __name__ == "__main__":
    run()
