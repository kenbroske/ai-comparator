from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, UploadFile, File
import sys
import os

# Fix import path (same trick as before)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from core.comparator import compare_docs

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow everything (for now)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/compare")
async def compare(file1: UploadFile = File(...), file2: UploadFile = File(...)):

    import os

    # Absolute temp paths
    base_dir = os.path.dirname(os.path.abspath(__file__))

    temp1_path = os.path.join(base_dir, "temp1.txt")
    temp2_path = os.path.join(base_dir, "temp2.txt")

    # Save files
    with open(temp1_path, "wb") as f:
        f.write(await file1.read())

    with open(temp2_path, "wb") as f:
        f.write(await file2.read())

    # Run comparison
    result = compare_docs(temp1_path, temp2_path)

    # Clean up
    os.remove(temp1_path)
    os.remove(temp2_path)

    return result