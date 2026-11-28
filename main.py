from brain import think
from microphone import listen
from speaker import speak


def main():
    print("Rocky is online.", flush=True)

    speak("Hello friend. I am back. Ready for adventure.")

    while True:
        try:
            question = listen()

            if not question or not any(c.isalnum() for c in question):
                continue

            print("You:", question, flush=True)

            if question.lower().strip(" .!?") in (
                "goodbye rocky",
                "stop rocky",
                "exit"
            ):
                speak("Goodbye friend. See you soon.")
                break

            print("Thinking...", flush=True)

            answer = think(question)

            if answer:
                speak(answer)

        except KeyboardInterrupt:
            print("\nRocky shutting down.")
            break

        except Exception as error:
            print(f"Error: {error}", flush=True)
            break


if __name__ == "__main__":
    main()