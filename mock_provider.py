import time 
from fastapi import FastAPI

app=FastAPI()

@app.post("/chat/completions")
def call_fake_provider():
    time.sleep(2)  # Simulate processing time
    return {
    "choices": [ { "message": { "content": "fake response from mock provider" } } ],
    "usage": { "total_tokens": 100 },
}