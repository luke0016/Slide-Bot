import requests
from prompt import slayt_prompt

ollama_url = "http://localhost:11434/api/generate"
model = "gemma3:4b"

def generate_slides(text:str) -> str:
    payload = {
        "model":model,
        "prompt":slayt_prompt.format(text=text),
        "stream":False 
    }
    
    r = requests.post(ollama_url, json= payload)
    r.raise_for_status       
    return r.json()["response"]