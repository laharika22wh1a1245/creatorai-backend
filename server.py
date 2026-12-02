
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
import requests

app = FastAPI(title="CreatorAI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://sage-kitsune-554b5c.netlify.app",
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

COLAB_API = "https://nebula-stage-entree.ngrok-free.dev"

@app.get("/")
def home():
    return {"message": "CreatorAI backend is running"}

@app.get("/health")
def health():
    return {"status": "healthy", "mode": "stable-diffusion"}

@app.post("/generate")
def generate_image(request: dict):
    prompt = request.get("prompt", "").strip()

    if not prompt:
        raise HTTPException(
            status_code=400,
            detail="Please enter an image prompt"
        )

    try:
        response = requests.post(
            f"{COLAB_API}/generate",
            json={"prompt": prompt},
            timeout=300
        )

        response.raise_for_status()

        return Response(
            content=response.content,
            media_type="image/png"
        )

    except requests.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Colab image generation failed: {error}"
        )

@app.get("/history")
def history():
    return {"images": []}