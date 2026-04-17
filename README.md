# AI Assistant Service (WMS)

## Overview
This is an AI-powered backend service built using FastAPI and Gemini API.  
It acts as a Warehouse Management System (WMS) assistant.

## Features
- AI-based question answering
- Domain-specific responses (warehouse, SKU, FIFO)
- Prompt engineering
- Logging and error handling
- Structured API responses

## Tech Stack
- Python
- FastAPI
- Gemini API
- Logging

## API Endpoint

### POST /ask

Request:
{
  "question": "What is SKU?"
}

Response:
{
  "status": "success",
  "data": {
    "question": "What is SKU?",
    "answer": "..."
  }
}

## How to Run

1. Clone repo
2. Create virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Add .env with API key
5. Run:
   uvicorn app.main:app --reload