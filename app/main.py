from fastapi import FastAPI
from app.schema import ChatRequest
from app.llm import llm
from app.prompts import SYSTEM_PROMPT
from app.memory import store_message, recall
from app.extractor import extract_fields
from app.database import Session, LeadDB

app = FastAPI()
sessions = {}
REQUIRED_FIELDS = ["name","email", "phone","employment_status", "income_range", "goals", "risk_profile"]
@app.post("/chat")
def chat(req: ChatRequest):
    
    # Initialize session
    if req.session_id not in sessions:
        if req.message == "__start__":
            return {
            "reply": "Hello! I'm your CRM assistant. How can I help you today?",
            "captured_data": {}
        }
        sessions[req.session_id] = {
            "history": [],
            "lead_data": {}
        }

    session = sessions[req.session_id]

    # Add user message to history
    session["history"].append({
        "role": "user",
        "content": req.message
    })

    # Call LLM
    response = llm.invoke([
        {"role": "system", "content": SYSTEM_PROMPT},
        *session["history"]
    ])

    bot_reply = response.content

    # Add bot response to history
    session["history"].append({
        "role": "assistant",
        "content": bot_reply
    })

    # Extract structured fields
    extracted = extract_fields(req.message)

    # Merge extracted data
    session["lead_data"].update({
        k: v for k, v in extracted.items() if v
    })

    return {
        "reply": bot_reply,
        "captured_data": session["lead_data"]
    }