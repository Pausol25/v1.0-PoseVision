import cv2

try:
    from .camera.camera import Camera
    from .ui.app import PoseApp
    from .vision.pose.mediapipe_pose import MediaPipePose
    from .vision.geometry.angles import GeometryUtils
except ImportError:  # pragma: no cover - allows running as `python src/main.py`
    from camera.camera import Camera
    from ui.app import PoseApp
    from vision.pose.mediapipe_pose import MediaPipePose
    from vision.geometry.angles import GeometryUtils


WINDOW_NAME = "PoseVision"


def should_quit(key: int) -> bool:
    return key in {ord("q"), ord("Q"), 27}


def draw_landmarks(frame, landmarks) -> None:
    if landmarks is None:
        return

    mp_pose = getattr(landmarks, "_mp_pose", None)
    if mp_pose is not None:
        return

    for landmark in landmarks.landmark:
        x = int(landmark.x * frame.shape[1])
        y = int(landmark.y * frame.shape[0])
        cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)


def run() -> None:
    camera = Camera(width=640, height=480)
    app = PoseApp(WINDOW_NAME)
    pose_detector = MediaPipePose()
    geometry = GeometryUtils()

    if not camera.start():
        print("No se pudo abrir la cámara")
        return

    cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)

    try:
        while True:
            frame = camera.read()
            if frame is None:
                break

            landmarks = pose_detector.detect(frame)
            draw_landmarks(frame, landmarks)

            cv2.putText(
                frame,
                "Presiona Q o Esc para salir",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

            if landmarks is not None:
                cv2.putText(
                    frame,
                    "Pose detectada",
                    (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2,
                )

            app.show_frame(frame)
            key = cv2.waitKey(1) & 0xFF
            if should_quit(key):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()
        pose_detector.close()


if __name__ == "__main__":
    run()
