# ============================================================
# Backend API for AI Chatbot (FastAPI)
# ============================================================

from pydantic import BaseModel
from typing import List
from fastapi import FastAPI
from ai import get_response_from_ai_agent

# Allowed Models
ALLOWED_MODEL_NAMES = [
    "llama3-70b-8192",
    "mixtral-8x7b-32768",
    "llama-3.3-70b-versatile",
    "gpt-4o-mini"
]

# Pydantic Model for Request
class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    allow_search: bool

# Initialize FastAPI
app = FastAPI(title="LangGraph AI Agent")

@app.post("/chat")
def chat_endpoint(request: RequestState):
    """
    API endpoint for AI chatbot with LangGraph + LLM tools.
    """
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": "Invalid model name. Kindly select a valid AI model."}

    llm_id = request.model_name
    query = " ".join(request.messages)  # Join list of messages into one string
    allow_search = request.allow_search
    provider = request.model_provider

    # Call AI Agent Function
    response = get_response_from_ai_agent(llm_id, query, allow_search, provider)

    # Return JSON Response
    return {"response": response}

# Run server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9999)
