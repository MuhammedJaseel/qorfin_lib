from fastapi import FastAPI, UploadFile, File
from deepface import DeepFace
import tempfile
import os

app = FastAPI()


@app.get("/")
async def root():
    return {"service": "Face_Service", "version": "0.0.1"}


@app.post("/compare")
async def compare(
    image1: UploadFile = File(...),
    image2: UploadFile = File(...)
):
    path1 = None
    path2 = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as f:
            f.write(await image1.read())
            path1 = f.name

        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as f:
            f.write(await image2.read())
            path2 = f.name

        result = DeepFace.verify(
            img1_path=path1,
            img2_path=path2,
            model_name="ArcFace",
            detector_backend="retinaface"
        )

        return {
            "same_person": result["verified"],
            "distance": result["distance"],
            "threshold": result["threshold"]
        }

    finally:
        if path1 and os.path.exists(path1):
            os.remove(path1)

        if path2 and os.path.exists(path2):
            os.remove(path2)
            
            
# python3 -m venv .venv
# source .venv/bin/activate
            
# pip install fastapi deepface python-multipart

# uvicorn app:app --host 127.0.0.1 --port 2701

# pm2 start .venv/bin/uvicorn \
#   --name face-service \
#   --interpreter none \
#   -- app:app --host 127.0.0.1 --port 2701