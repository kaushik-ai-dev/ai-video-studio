import requests

video_url = "https://cdn2.apiframe.ai/videos/05cd05a4-0952-457b-aac1-0fe0bdbf69e7.mp4"

response = requests.get(video_url)

with open("my_first_seedance_video.mp4", "wb") as file:
    file.write(response.content)

print("✅ Video downloaded successfully!")