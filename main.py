from fastapi import FastAPI
from pydantic import BaseModel
from router import ask

app=FastAPI() 

class UserPrompt(BaseModel):
    prompt:str

@app.post("/chat")
def chat(request: UserPrompt):
    output, tokens_used, model_used = ask(request.prompt)
    return {"output": output, "tokens_used": tokens_used, "model_used": model_used}

