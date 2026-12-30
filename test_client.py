import httpx 

res=httpx.post("http://127.0.0.1:8000/chat", headers={"x-api-key": "ravi-123"}, json={"prompt":"say hii anushka"}, timeout=30)

print(res.json())