from fastapi import FastAPI, HTTPException
from datetime import datetime
import time
from uuid import uuid4
from typing import List, Optional
import logging

from models.models import ChatbotQuery, ChatbotResponse
from services.rag_service import rag_service

# Configure basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI-Native Textbook RAG Chatbot API",
    version="1.0.0",
    description="API for interacting with the AI-Native Textbook RAG Chatbot."
)

@app.get("/health", summary="Health Check")
async def health_check():
    """
    Returns the health status of the chatbot service.
    """
    logger.info("Health check requested.")
    return {"status": "ok", "timestamp": datetime.now().isoformat()}

@app.post("/query", response_model=ChatbotResponse, summary="Submit Chatbot Query")
async def submit_chatbot_query(query: ChatbotQuery):
    """
    Submits a user query to the RAG chatbot and receives an AI-generated response.
    """
    logger.info(f"Received query: {query.query_text} (Context: {'Yes' if query.context_text else 'No'})")

    if not query.query_text:
        logger.warning("Query text was empty.")
        raise HTTPException(status_code=400, detail="Query text cannot be empty.")
    
    # Generate a response ID if not provided, or ensure it's a UUID
    if not query.response_id:
        query.response_id = uuid4()
    elif not isinstance(query.response_id, UUID):
        try:
            query.response_id = UUID(str(query.response_id))
        except ValueError:
            logger.error(f"Invalid response_id format: {query.response_id}")
            raise HTTPException(status_code=400, detail="Invalid response_id format.")

    try:
        response = await rag_service.get_rag_response(query)
        logger.info(f"Successfully processed query {query.query_id}. Response ID: {response.response_id}")
        return response
    except Exception as e:
        logger.exception(f"Error processing query {query.query_id}: {e}")
        raise HTTPException(status_code=500, detail=f"An error occurred while processing your request: {e}")

