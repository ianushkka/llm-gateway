from fastapi import FastAPI , Header , HTTPException
from pydantic import BaseModel
from router import ask

app=FastAPI() 

myGatewayKeys={
    "ravi-123": "ravi",
    "priya-456": "priya",
    "john-789": "john",
    "alice-101": "alice",
    }

class UserPrompt(BaseModel):
    prompt:str

# class Header(BaseModel):
#     x_api_key: str 
#     x_api_key in myGatewayKeys


@app.post("/chat")
def chat(request: UserPrompt, x_api_key: str = Header()):
    if x_api_key not in myGatewayKeys:
        raise HTTPException(status_code=401, detail="Unauthorized: Invalid API key")
    output, tokens_used, model_used = ask(request.prompt)
    return {"output": output, "tokens_used": tokens_used, "model_used": model_used}

