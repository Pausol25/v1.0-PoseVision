import cv2


class PoseApp:
    """Interfaz básica de la aplicación."""

    def __init__(self, window_name: str = "PoseVision") -> None:
        self.window_name = window_name

    def show_frame(self, frame) -> None:
        cv2.imshow(self.window_name, frame)
        cv2.waitKey(1)
