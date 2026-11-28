import os
import cv2
import time
from pathlib import Path
from picamera2 import Picamera2

os.environ.setdefault("DISPLAY", ":0")
os.environ.setdefault(
    "XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}"
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "identity/owner_model.yml"

THRESHOLD = 65

detector = cv2.CascadeClassifier(
    "/usr/share/opencv4/haarcascades/"
    "haarcascade_frontalface_default.xml"
)

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(str(MODEL_PATH))

camera = Picamera2()

camera.configure(
    camera.create_preview_configuration(
        main={"size": (640, 480), "format": "RGB888"}
    )
)

camera.start()

try:
    time.sleep(2)

    while True:
        frame = camera.capture_array()

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)

        faces = detector.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=4,
            minSize=(40, 40)
        )

        for x, y, w, h in faces:
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (200, 200))

            label, distance = recognizer.predict(face)

            if label == 0 and distance < THRESHOLD:
                name = "Ketan"
                color = (0, 255, 0)
            else:
                name = "Unknown"
                color = (0, 0, 255)

            cv2.rectangle(
                frame, (x, y), (x+w, y+h),
                color, 3
            )

            cv2.putText(
                frame,
                f"{name} | {distance:.1f}",
                (x, max(25, y-10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7, color, 2
            )

        cv2.imshow("Rocky - Owner Recognition", frame)

        if cv2.waitKey(1) == 27:
            break

except KeyboardInterrupt:
    pass

finally:
    camera.stop()
    camera.close()
    cv2.destroyAllWindows()