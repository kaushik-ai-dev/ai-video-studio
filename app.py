from fastapi import FastAPI
from models.video import VideoRequest
from generator import generate_video

app = FastAPI()
@app.get("/")
def home():
    return{
        "message": "AI Video Studio API",
        "Version":"1.0"
    }
    
@app.post("/generate-video")

def create_video(request: VideoRequest):
    return generate_video(request.prompt)


