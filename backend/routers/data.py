from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from typing import List
from ..schemas import SensorDataCreate
# from ..database import get_db # will implement later
import shutil
import os

router = APIRouter(
    prefix="/api/data",
    tags=["data"],
    responses={404: {"description": "Not found"}},
)

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload/image")
async def upload_image(file: UploadFile = File(...)):
    try:
        file_location = f"{UPLOAD_DIR}/{file.filename}"
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        return {"filename": file.filename, "location": file_location, "message": "Image uploaded successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sensors")
async def ingest_sensor_data(data: SensorDataCreate):
    # Here we would save to DB
    return {"message": "Data received", "data": data}
