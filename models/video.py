from pydantic import BaseModel
class VideoRequest(BaseModel):
    prompt: str
    