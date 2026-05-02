from fastapi import APIRouter, HTTPException
from models.schemas import ChatRequest, ChatResponse
from services.intent_classifier import classify_intent, extract_entities
from services.ai_generator import generate_ai_response
from utils.logger import setup_logger

logger = setup_logger(__name__)
router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    try:
        intent, confidence = classify_intent(request.message)
        entities = extract_entities(request.message)
        ctx = request.context
        if entities and ctx:
            if "age"   in entities and not ctx.age:   ctx.age   = entities["age"]
            if "state" in entities and not ctx.state: ctx.state = entities["state"]
        result = generate_ai_response(
            query=request.message, intent=intent,
            user_context=ctx,
            conversation_history=request.conversation_history or []
        )
        return ChatResponse(
            reply=result["reply"], intent=result["intent"],
            workflow_steps=result.get("workflow_steps"),
            sources=result.get("sources"),
            quick_actions=result.get("quick_actions"),
            confidence=confidence
        )
    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
