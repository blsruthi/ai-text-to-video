from fastapi import FastAPI
from pydantic import BaseModel
import replicate
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

class VideoRequest(BaseModel):
    prompt: str
    style: str

@app.get("/")
def root():
    return {"message": "AI Text to Video API is running 🚀"}

@app.post("/generate-video")
def generate_video(data: VideoRequest):
    full_prompt = f"{data.prompt}, style: {data.style}"

    # Placeholder response (we will connect AI model next)
    return {
        "status": "success",
        "prompt_used": full_prompt,
        "video_url": "https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4"
    }
