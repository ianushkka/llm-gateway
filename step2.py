import httpx 
from dotenv import load_dotenv
import os

load_dotenv()

url="https://api.groq.com/openai/v1/chat/completions"
key=os.getenv("GROQ_API_KEY")

headers = {"Authorization": f"Bearer {key}"}

body = {
    "model": "openai/gpt-oss-20b",
    "messages": [{"role": "user", "content": "Say hi"}],
    "max_completion_tokens": 150,
}


res = httpx.post(url, headers=headers, json=body, timeout=30) 

print(res.status_code)
print(res.json())

print(res.json()["choices"][0]["message"]["content"])
print(res.json()["usage"]["total_tokens"])