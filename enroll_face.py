import os
import cv2
import time
from pathlib import Path
from picamera2 import Picamera2

os.environ.setdefault("DISPLAY", ":0")
os.environ.setdefault(
    "XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}"
)

OUTPUT_DIR = Path(__file__).resolve().parent / "identity/ketan"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.chmod(0o700)

detector = cv2.CascadeClassifier(
    "/usr/share/opencv4/haarcascades/"
    "haarcascade_frontalface_default.xml"
)

camera = Picamera2()
camera.configure(
    camera.create_preview_configuration(
        main={"size": (640, 480), "format": "RGB888"}
    )
)

camera.start()

count = 0
last_capture = 0
TOTAL_IMAGES = 50

try:
    time.sleep(2)

    while count < TOTAL_IMAGES:
        frame = camera.capture_array()

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)

        faces = detector.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=4,
            minSize=(40, 40)
        )

        if len(faces) == 1:
            x, y, w, h = faces[0]

            cv2.rectangle(
                frame, (x, y), (x+w, y+h),
                (0, 255, 0), 3
            )

            if time.monotonic() - last_capture >= 0.8:
                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (200, 200))

                filename = OUTPUT_DIR / f"face_{count+1:03d}.png"

                if cv2.imwrite(str(filename), face):
                    filename.chmod(0o600)
                    count += 1
                    last_capture = time.monotonic()
                    print(f"Saved {count}/{TOTAL_IMAGES}")

        cv2.putText(
            frame,
            f"Enrollment: {count}/{TOTAL_IMAGES}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (0, 255, 0), 2
        )

        cv2.imshow("Rocky - Owner Enrollment", frame)

        if cv2.waitKey(1) == 27:
            break

except KeyboardInterrupt:
    pass

finally:
    camera.stop()
    camera.close()
    cv2.destroyAllWindows()

print(f"Saved {count} facial images.")