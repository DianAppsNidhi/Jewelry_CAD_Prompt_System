from fastapi import FastAPI, UploadFile, File, Form
import os, shutil, uuid

from gemini_parser import parse_prompt
from geometry.processor import process_model

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = FastAPI(title="Jewelry CAD Prompt System")

@app.post("/process")
async def process_stl(file: UploadFile = File(...), prompt: str = Form(...)):
    # Save uploaded file
    input_path = os.path.join(UPLOAD_DIR, f"{uuid.uuid4()}.stl")
    with open(input_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Step 1: Parse prompt using Gemini
    params = parse_prompt(prompt)
    operations = params.get("operations", [])

    # Step 2: Process geometry
    output_file = process_model(input_path, operations)

    return {
        "message": "Processing complete",
        "operations": operations,
        "output_file": output_file
    }