import os
import shutil

from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from rag_service import process_pdf, generate_answer


app = FastAPI(
    title="AI Product Enquiry Chatbot",
    description="RAG-based product enquiry assistant",
    version="1.0.0"
)


UPLOAD_DIR = "documents"

os.makedirs(UPLOAD_DIR, exist_ok=True)


# Request schema

class ChatRequest(BaseModel):
    question: str


# Home API

@app.get("/")
def home():

    return {
        "message": "AI Product Enquiry Chatbot is running"
    }


# PDF Upload API

@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    filename = Path(file.filename or "").name

    if not filename.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    upload_folder = os.path.join(
        UPLOAD_DIR,
        str(uuid4())
    )

    os.makedirs(upload_folder, exist_ok=True)

    file_path = os.path.join(
        upload_folder,
        filename
    )

    try:

        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        total_chunks = process_pdf(file_path)

        return {
            "message": "PDF uploaded and processed successfully",
            "filename": filename,
            "total_chunks": total_chunks
        }

    except Exception as e:

        print("Upload error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to process PDF"
        )

    finally:

        file.file.close()


# Chat API

@app.post("/chat")
def chat(request: ChatRequest):

    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:

        answer = generate_answer(question)

        return {
            "question": question,
            "answer": answer
        }

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Please upload a PDF first"
        )

    except Exception as e:

        print("Chat error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to generate answer"
        )