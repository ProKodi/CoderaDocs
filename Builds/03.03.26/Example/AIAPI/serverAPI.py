


# pip install fastapi uvicorn
from fastapi import FastAPI, Request, Body
from pydantic import BaseModel
import uvicorn



app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello API"}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}


class Message(BaseModel):
    text: str
    user_id: int

@app.post("/analyze")
def analyze(data: Message):
    return {
        "received_text": data.text,
        "user": data.user_id
    }


@app.post("/test")
def test(text: str = Body(), age: int = Body()):
    return {"text": text, "age": age}



@app.post("/raw")
async def raw(request: Request):
    data = await request.json()
    return {"you_sent": data}


@app.get("/search")
def search(q: str, page: int = 1):
    return {"query": q, "page": page}



uvicorn.run(app, host="127.0.0.1", port=8000)