from fastapi import FastAPI , Header , HTTPException
from pydantic import BaseModel
from router import ask

from db import save_request, tokens_used_today

app=FastAPI() 

myGatewayKeys={
    "ravi-123": "ravi",
    "priya-456": "priya",
    "john-789": "john",
    "alice-101": "alice",
}

DAILY_LIMIT=500

class UserPrompt(BaseModel):
    prompt:str

# class Header(BaseModel):
#     x_api_key: str 
#     x_api_key in myGatewayKeys


@app.post("/chat")
def chat(request: UserPrompt, x_api_key: str = Header()):
    if x_api_key not in myGatewayKeys:
        raise HTTPException(status_code=401, detail="Unauthorized: Invalid API key")

    if(tokens_used_today(myGatewayKeys[x_api_key]) >= DAILY_LIMIT):
        raise HTTPException(status_code=429, detail="Daily limit exceeded")
    
    output, tokens_used, model_used = ask(request.prompt)

    save_request(myGatewayKeys[x_api_key], model_used, tokens_used)

    return {"output": output, "tokens_used": tokens_used, "model_used": model_used}

