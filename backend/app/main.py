
from fastapi import FastAPI, UploadFile

app = FastAPI(title="AI Document Intelligence Platform")

@app.get("/")
def home():
    return {"message":"AI Document Intelligence Platform"}

@app.post("/upload")
async def upload_document(file: UploadFile):
    return {"filename": file.filename, "status": "uploaded"}
