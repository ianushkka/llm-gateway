import httpx 
from dotenv import load_dotenv
import os

load_dotenv()

url="https://api.groq.com/openai/v1/chat/completions"
key=os.getenv("GROQ_API_KEY")



def groqCall(prompt) :
    headers = {"Authorization": f"Bearer {key}"}

    body = {
        "model": "openai/gpt-oss-20b",
        "messages": [{"role": "user", "content": prompt}],
        "max_completion_tokens": 150,
    }

    res = httpx.post(url, headers=headers, json=body, timeout=30)
    res.raise_for_status()  # Raise an exception for HTTP errors

    return res.json()["choices"][0]["message"]["content"], res.json()["usage"]["total_tokens"] #output, tokens used


