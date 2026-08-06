import cv2
import mediapipe as mp


class MediaPipePose:
    """Clase base para detectar landmarks de pose con MediaPipe."""

    def __init__(self, static_image_mode: bool = False, min_detection_confidence: float = 0.5) -> None:
        self.pose = mp.solutions.pose.Pose(
            static_image_mode=static_image_mode,
            min_detection_confidence=min_detection_confidence,
        )

    def detect(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.pose.process(rgb_frame)
        return results.pose_landmarks

    def close(self) -> None:
        self.pose.close()
