from fastapi import APIRouter
from schemas.chat_schema import ChatRequest, ChatResponse
from core.rag_pipeline import generate_answer

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
def chat(req: ChatRequest):
    answer = generate_answer(req.question)
    return ChatResponse(answer=answer)