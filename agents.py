import requests

requests.post("http://localhost:11434/api/chat",json={
    "model":"qwen2.5-coder:1.5b"})

