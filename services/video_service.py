import time
import requests
from config import API_KEY

HEADERS = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

GENERATE_URL = "https://api.apiframe.ai/v2/videos/generate"


def generate_and_wait(prompt):
    payload = {
        "model": "seedance-2-fast",
        "prompt": prompt,
        "seedanceParams": {
            "duration": 4,
            "resolution": "480p",
            "generate_audio": False
        }
    }

    response = requests.post(
        GENERATE_URL,
        headers=HEADERS,
        json=payload
    )

    job = response.json()

    job_id = job["jobId"]

    print("Job Created:", job_id)

    while True:

        status_url = f"https://api.apiframe.ai/v2/jobs/{job_id}"

        status = requests.get(
            status_url,
            headers=HEADERS
        ).json()

        print("Current Status:", status["status"])

        if status["status"] == "COMPLETED":
            return status

        if status["status"] == "FAILED":
            return status

        time.sleep(5)