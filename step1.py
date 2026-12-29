import httpx 
from dotenv import load_dotenv
import os

load_dotenv()

key=os.getenv("GEMINI_API_KEY")

url="https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"


def geminiCall(prompt) :
    headers = {"Authorization": f"Bearer {key}"}

    body = {
    "model": "gemini-3.5-flash-lite", 
    "messages": [{"role": "user", "content": prompt}],
    "max_tokens": 150,
    }

    res = httpx.post(url, headers=headers, json=body, timeout=30) 

    res.raise_for_status()  # Raise an exception for HTTP errors
    return res.json()["choices"][0]["message"]["content"], res.json()["usage"]["total_tokens"] #output, tokens used