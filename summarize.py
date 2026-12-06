import os
import requests
from dotenv import load_dotenv

load_dotenv()

AUTH_KEY = os.getenv("GIGACHAT_AUTH_KEY")
URL = "https://gigachat.devices.sberbank.ru/api/v1/chat/completions"

def get_token():
    headers = {
        "Authorization": f"Basic {AUTH_KEY}",
        "RqUID": os.getenv("GIGACHAT_RQUID"),
        "Content-Type": "application/x-www-form-urlencoded",
    }
    resp = requests.post(
        "https://ngw.devices.sberbank.ru:9443/api/v2/oauth",
        headers=headers,
        data={"scope": "GIGACHAT_API_PERS"},
        verify=False,
    )
    return resp.json()["access_token"]

def summarize(text: str, token: str) -> str:
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    payload = {
        "model": "GigaChat",
        "messages": [
            {"role": "system", "content": "Ты помощник студента. Отвечай структурировано."},
            {"role": "user", "content": f"Сделай краткий конспект и выдели 3 главных термина:\n\n{text}"},
        ],
        "temperature": 0.3,
    }
    resp = requests.post(URL, headers=headers, json=payload, verify=False)
    return resp.json()["choices"][0]["message"]["content"]

if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        text = f.read()
    token = get_token()
    result = summarize(text, token)
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(result)
    print("Готово. Результат в output.txt")
