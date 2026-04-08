from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Query(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "NL2SQL API Running"}

@app.post("/chat")
def chat(q: Query):
    return {"question": q.question, "message": "Demo response"}

@app.get("/health")
def health():
    return {"status": "ok"}
