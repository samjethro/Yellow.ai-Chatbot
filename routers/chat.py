from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import ChatMessage
from schemas import ChatRequest
from auth import get_current_user
from datetime import datetime
import os

# Gemini client
from vertexai.generative_models import GenerativeModel
from vertexai import init as vertex_init

router = APIRouter()

# Init Vertex
project_id = os.getenv("GCP_PROJECT_ID")
location = os.getenv("GCP_LOCATION")
model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

if project_id and location:
    try:
        vertex_init(project=project_id, location=location)
        gemini_model = GenerativeModel(model_name)
    except Exception:
        gemini_model = None
else:
    gemini_model = None


@router.post("/chat/{project_id}")
def chat_with_agent(
    project_id: int,
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    user_message = ChatMessage(
        project_id=project_id,
        role="user",
        content=request.text,
        timestamp=datetime.utcnow(),
    )
    db.add(user_message)
    db.commit()
    db.refresh(user_message)

    try:
        if gemini_model:
            response = gemini_model.generate_content(request.text)
            reply_text = response.candidates[0].content.parts[0].text
        else:
            raise Exception("Gemini not available")
    except Exception as e:
        # 👇 Fallback response
        reply_text = f"(Demo reply) You said: {request.text}"

    ai_message = ChatMessage(
        project_id=project_id,
        role="assistant",
        content=reply_text,
        timestamp=datetime.utcnow(),
    )
    db.add(ai_message)
    db.commit()
    db.refresh(ai_message)

    return {"reply": reply_text}
