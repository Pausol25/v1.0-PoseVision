import cv2


class Camera:
    """Wrapper simple para capturar frames desde la webcam."""

    def __init__(self, width: int = 1920, height: int = 1080) -> None:
        self.width = width
        self.height = height
        self.cap = cv2.VideoCapture(0)

    def start(self) -> bool:
        if not self.cap.isOpened():
            return False
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        return True

    def read(self):
        return self.cap.read()[1]

    def release(self) -> None:
        if self.cap.isOpened():
            self.cap.release()

    
