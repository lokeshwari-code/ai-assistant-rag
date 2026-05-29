from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import shutil
import os

from rag_pipeline import (
    create_vectorstore,
    ask_question,
    llm
)

from agent import run_agent

app = FastAPI(
    title="AI Assistant with RAG and Tools"
)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

vectorstore = None


class QuestionRequest(BaseModel):
    question: str


# --------------------
# Upload PDF
# --------------------
@app.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):
    global vectorstore

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    vectorstore = create_vectorstore(
        file_path
    )

    return {
        "message": "PDF uploaded successfully",
        "file_name": file.filename
    }


# --------------------
# RAG Question
# --------------------
@app.post("/ask")
async def ask(
    req: QuestionRequest
):
    global vectorstore

    if vectorstore is None:
        return {
            "error": "Please upload PDF first"
        }

    answer = ask_question(
        vectorstore,
        req.question
    )

    return {
        "question": req.question,
        "answer": answer
    }


# --------------------
# General Chat
# --------------------
@app.post("/chat")
async def chat(
    req: QuestionRequest
):

    response = llm.invoke(
        req.question
    )

    return {
        "question": req.question,
        "answer": response.content
    }


# --------------------
# Tool Agent
# --------------------
@app.post("/agent")
async def agent_endpoint(
    req: QuestionRequest
):

    result = run_agent(
        req.question
    )

    return {
        "question": req.question,
        "answer": result
    } 