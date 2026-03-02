


# pip install ollama
from ollama import chat

messages = []

chat(
    model="mistral:7b",
    messages=[{"role": "user", "content": "ping"}],
)


while True:
    text = input("You: ")

    messages.append({"role": "user", "content": text})

    response = chat(
        model="mistral:7b",
        messages=messages,
    )

    answer = response["message"]["content"]
    print("AI:", answer)

    messages.append({"role": "assistant", "content": answer})
