from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv

from agent.document_loader import load_and_chop_pdf
from agent.vector_store import put_pieces_in_cabinet
from agent.core_agent import ask_the_chef

load_dotenv()

app = FastAPI(
    title="B2B Intelligence Agent API",
    description="Autonomous agent for document analysis and risk assessment",
    version="1.0.0"
)
class CustomerOrder(BaseModel):
    question: str

@app.get("/health")
async def health_check():
    return {"status": "active", "message": "Agent engine is running securely."}

@app.post("/ingest")
async def ingest_document():
    try:
        chopped_pieces = load_and_chop_pdf("sample.pdf")
        put_pieces_in_cabinet(chopped_pieces)
        return {"status": "success", "message": f"Stored {len(chopped_pieces)} pieces in Pinecone!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/ask")
async def ask_agent(order: CustomerOrder):
    try:
        result = ask_the_chef(order.question)
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}