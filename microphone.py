import os
import io
import wave
from collections import deque

import numpy as np
import sounddevice as sd
import webrtcvad
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ["GROQ_API_KEY"])

SAMPLE_RATE = 48000
FRAME_MS = 30
FRAME_SIZE = SAMPLE_RATE * FRAME_MS // 1000

MIC_DEVICE = 0
SILENCE_SECONDS = 0.8
MAX_DURATION = 30

START_THRESHOLD = 300
CONTINUE_THRESHOLD = 150


def listen():
    vad = webrtcvad.Vad(3)

    frames = []
    pre_buffer = deque(maxlen=20)
    recent_speech = deque(maxlen=10)

    speech_started = False
    silent_frames = 0

    silence_limit = int(SILENCE_SECONDS * 1000 / FRAME_MS)
    max_frames = int(MAX_DURATION * 1000 / FRAME_MS)

    print("Waiting for you to speak...", flush=True)

    with sd.RawInputStream(
        device=MIC_DEVICE,
        samplerate=SAMPLE_RATE,
        blocksize=FRAME_SIZE,
        channels=1,
        dtype="int16"
    ) as stream:

        # Allow microphone to settle
        for _ in range(10):
            stream.read(FRAME_SIZE)

        while True:
            data, overflowed = stream.read(FRAME_SIZE)
            frame = bytes(data)

            samples = np.frombuffer(
                frame, dtype=np.int16
            ).astype(np.float64)

            rms = np.sqrt(np.mean(samples ** 2))
            is_speech = vad.is_speech(frame, SAMPLE_RATE)

            if not speech_started:
                pre_buffer.append(frame)

                detected = is_speech and rms > START_THRESHOLD
                recent_speech.append(detected)

                if sum(recent_speech) >= 2:
                    speech_started = True
                    frames.extend(pre_buffer)
                    print("Listening...", flush=True)

            else:
                frames.append(frame)

                if is_speech and rms > CONTINUE_THRESHOLD:
                    silent_frames = 0
                else:
                    silent_frames += 1

                if silent_frames >= silence_limit:
                    break

                if len(frames) >= max_frames:
                    break

    print("Understanding your speech...", flush=True)

    audio = io.BytesIO()

    with wave.open(audio, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(b"".join(frames))

    transcription = client.audio.transcriptions.create(
        file=("recording.wav", audio.getvalue()),
        model="whisper-large-v3-turbo",
        language="en"
    )

    return transcription.text.strip()


if __name__ == "__main__":
    text = listen()
    print("You said:", text)