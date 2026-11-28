import subprocess
import sys
import wave
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
VOICE_MODEL = BASE_DIR / "voices/en_US-ryan-medium.onnx"
OUTPUT_FILE = BASE_DIR / "speech.wav"


def add_silence(filename, seconds=1.5):
    with wave.open(str(filename), "rb") as wav:
        params = wav.getparams()
        audio = wav.readframes(wav.getnframes())

    silence = b"\x00" * (
        int(params.framerate * seconds)
        * params.sampwidth
        * params.nchannels
    )

    with wave.open(str(filename), "wb") as wav:
        wav.setparams(params)
        wav.writeframes(silence + audio)


def speak(text: str):
    if not text.strip():
        return

    print("Rocky:", text, flush=True)

    start = time.perf_counter()

    subprocess.run(
        [
            sys.executable,
            "-m", "piper",
            "-m", str(VOICE_MODEL),
            "-f", str(OUTPUT_FILE)
        ],
        input=text,
        text=True,
        check=True
    )

    print(f"Voice generated in {time.perf_counter() - start:.2f}s")

    add_silence(OUTPUT_FILE, seconds=1.5)

    subprocess.run(
        ["pw-play", str(OUTPUT_FILE)],
        check=True
    )


if __name__ == "__main__":
    speak("Hello friend. Today is a beautiful day. "
          "We have many things to explore together.")