import os
from dotenv import load_dotenv
import httpx

load_dotenv()

PROVIDERS = {
    "gemini": {"url": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", "key": os.getenv("GEMINI_API_KEY"), "model": "gemini-3.5-flash-lite"},
    "groq":   {"url": "https://api.groq.com/openai/v1/chat/completions",   "key": os.getenv("GROQ_API_KEY"),   "model": "openai/gpt-oss-20b"},
    "mock":   {"url": "http://127.0.0.1:8001/chat/completions", "key": "none", "model": "mock"},
}

def call_provider(provider_name, prompt):
    if(provider_name not in PROVIDERS):
        raise ValueError(f"Provider '{provider_name}' is not supported. Supported providers are: {list(PROVIDERS.keys())}")  

    provider = PROVIDERS[provider_name]
    headers = {"Authorization": f"Bearer {provider['key']}"}
    body = {
            "model": provider["model"],
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 150,
        }

    res = httpx.post(provider["url"], headers=headers, json=body, timeout=30)
    res.raise_for_status()  # Raise an exception for HTTP errors
    
    return res.json()["choices"][0]["message"]["content"], res.json()["usage"]["total_tokens"] #output, tokens used
    