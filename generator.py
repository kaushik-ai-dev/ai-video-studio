#Send the Request to ApiFrame
import requests
from config import API_KEY

url = "https://api.apiframe.ai/v2/videos/generate"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

prompt = input("Enter your video prompt: ")

payload = {
    "model": "seedance-2-fast",
    "prompt": prompt,
    "seedanceParams": {
        "duration": 4,
        "resolution": "480p",
        "generate_audio": False
    }
}

response = requests.post(url, headers=headers, json=payload)

print("Status Code:", response.status_code)
print(response.json())