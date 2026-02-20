import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral"

PROMPT = """
Generate a motivational quote by a famous person.

Rules:
- Include author name
- Add 2 or 3 relevant hashtags
- Total characters under 230
- No emojis
- No explanations

Format exactly like this:

"quote text"
— Author
#hashtag1 #hashtag2
"""
def is_ollama_ready():
    try:
        response = requests.get("http://localhost:11434", timeout=5)
        return response.status_code == 200
    except:
        return False

def generate_tweet():
    if not is_ollama_ready():
        raise Exception("Ollama not running")
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": PROMPT,
            "stream": False
        },
        timeout=60
    )
    return response.json()["response"].strip()
