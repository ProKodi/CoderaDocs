



# pip install fastapi uvicorn
from fastapi import FastAPI
import uvicorn
from ollama import chat


app = FastAPI()


chat(
    model="gemma3:1b",
    messages=[{"role": "user", "content": "ping"}],
    max_tokens=100,
    n_ctx=2048,  # общий контекст
)


@app.get("/answer")
async def GetAnswer(mess: str):
    """ Метод необходимый для ответа на одиночные сообщения """
    
    response = chat(
        model="gemma3:1b",
        messages= [{"role": "user", "content": mess}],
        max_tokens=100
    )

    return {
        "message": response["message"]["content"],
    }








uvicorn.run(app, host="127.0.0.1", port=8000)
