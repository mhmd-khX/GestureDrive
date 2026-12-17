import cv2
import time
import mediapipe as mp

from picamera2 import Picamera2
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Initialize Raspberry Pi camera
camera = Picamera2()
camera.configure(
    camera.create_preview_configuration(
        main={"format": "RGB888", "size": (640, 480)}
    )
)
camera.start()
time.sleep(2)

# Load MediaPipe hand landmark model
base_options = python.BaseOptions(
    model_asset_path="models/hand_landmarker.task"
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2
)

detector = vision.HandLandmarker.create_from_options(options)

start_time = time.time()

try:
    print("Hand detection started. Press Q to quit.")

    while True:
        # Capture camera frame
        frame = camera.capture_array()

        # Convert frame to MediaPipe image
        rgb_frame = cv2.cvtColor(
            frame, cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        timestamp_ms = int(
            (time.time() - start_time) * 1000
        )

        # Detect hand landmarks
        results = detector.detect_for_video(
            mp_image, timestamp_ms
        )

        # Draw detected landmarks
        if results.hand_landmarks:
            for hand_landmarks in results.hand_landmarks:

                for landmark in hand_landmarks:
                    x = int(landmark.x * frame.shape[1])
                    y = int(landmark.y * frame.shape[0])

                    cv2.circle(
                        frame, (x, y), 5,
                        (0, 255, 0), -1
                    )

                # Connect hand landmarks
                for connection in vision.HandLandmarksConnections.HAND_CONNECTIONS:
                    start = hand_landmarks[connection.start]
                    end = hand_landmarks[connection.end]

                    x1 = int(start.x * frame.shape[1])
                    y1 = int(start.y * frame.shape[0])
                    x2 = int(end.x * frame.shape[1])
                    y2 = int(end.y * frame.shape[0])

                    cv2.line(
                        frame, (x1, y1), (x2, y2),
                        (255, 0, 0), 2
                    )

        cv2.imshow("GestureDrive Hand Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    camera.stop()
    camera.close()
    detector.close()
    cv2.destroyAllWindows()
    print("Hand detection stopped")
