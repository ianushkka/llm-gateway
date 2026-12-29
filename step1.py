import httpx 
from dotenv import load_dotenv
import os

load_dotenv()

key=os.getenv("GEMINI_API_KEY")

url="https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"

headers = {"Authorization": f"Bearer {key}"}

body = {
    "model": "gemini-3.5-flash-lite",
    "messages": [{"role": "user", "content": "Say hi"}],
    "max_tokens": 150,
}

res = httpx.post(url, headers=headers, json=body, timeout=30) 
print(res.json()["choices"][0]["message"]["content"])
print(res.json()["usage"]["total_tokens"])