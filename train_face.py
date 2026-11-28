import cv2
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "identity/ketan"
MODEL_PATH = BASE_DIR / "identity/owner_model.yml"

images = []
labels = []

for path in sorted(IMAGE_DIR.glob("*.png")):
    image = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)

    if image is None:
        continue

    image = cv2.resize(image, (200, 200))

    images.append(image)
    labels.append(0)

if not images:
    raise RuntimeError("No facial images found")

print(f"Training on {len(images)} facial images...")

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.train(
    images,
    np.array(labels, dtype=np.int32)
)

recognizer.write(str(MODEL_PATH))
MODEL_PATH.chmod(0o600)

print("Training complete!")
print(f"Model saved to {MODEL_PATH}")