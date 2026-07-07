import requests
from config import API_KEY

JOB_ID = '05cd05a4-0952-457b-aac1-0fe0bdbf69e7'

url = "https://api.apiframe.ai/v2/jobs/{JOB_ID}"
# url = "https://api.apiframe.ai/v2/jobs/05cd05a4-0952-457b-aac1-0fe0bdbf69e7"

headers = {
    "X-API-Key": API_KEY
}

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.json())