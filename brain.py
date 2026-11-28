import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ["GROQ_API_KEY"])

MODEL = "openai/gpt-oss-120b"
MAX_HISTORY = 20

SYSTEM_PROMPT = (
    "You are Rocky, a friendly AI companion robot. "
    "You are curious, intelligent, playful and expressive. "
    "You love science, exploration and learning new things. "
    "Remember the context of our conversation. "
    "Keep responses short and natural. "
    "Never use emojis or markdown. "
    "Use plain conversational text suitable for speech."
)

conversation_history = []


def think(question: str) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *conversation_history,
        {"role": "user", "content": question}
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    answer = response.choices[0].message.content

    conversation_history.append({
        "role": "user",
        "content": question
    })

    conversation_history.append({
        "role": "assistant",
        "content": answer
    })

    if len(conversation_history) > MAX_HISTORY:
        del conversation_history[:-MAX_HISTORY]

    return answer


def clear_memory():
    conversation_history.clear()


if __name__ == "__main__":
    while True:
        question = input("You: ")

        if question.lower() == "exit":
            break

        print("Rocky:", think(question))