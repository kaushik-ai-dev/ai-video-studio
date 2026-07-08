import requests
from config import API_KEY

url = "https://api.apiframe.ai/v2/videos/generate"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

def generate_video(prompt):
    payload = {
        "model": "seedance-2-fast",
        "prompt": prompt,
        "seedanceParams": {
            "duration": 4,
            "resolution": "480p",
            "generate_audio": False
        }
    }
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        return{
        "success": True,
        "status_code": response.status_code,
        "data": response.json()
        }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
   
