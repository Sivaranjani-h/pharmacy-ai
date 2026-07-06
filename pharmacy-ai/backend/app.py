import os
import shutil
from fastapi import FastAPI, UploadFile
from ocr import extract_text
from matcher import find_medicine

app = FastAPI()

@app.post("/scan")
async def scan(file: UploadFile):

    upload_dir = os.path.join(
        os.path.dirname(__file__),
        "uploads"
    )

    os.makedirs(upload_dir, exist_ok=True)

    path = os.path.join(
        upload_dir,
        file.filename
    )

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text(path)

    medicine = find_medicine(extracted_text)

    return {
        "ocr_text": extracted_text,
        "medicine": medicine
    }