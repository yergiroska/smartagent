from fastapi import APIRouter, Request
from app.schemas.chat import ChatRequest, ChatResponse
from app.agent.graph import get_agent
from app.limiter import limiter, CHAT_RATE_LIMIT

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/", response_model=ChatResponse)
@limiter.limit(CHAT_RATE_LIMIT)
def chat(request: Request, payload: ChatRequest):
    agent = get_agent()

    config = {"configurable": {"thread_id": payload.session_id}}

    result = agent.invoke(
        {"messages": [{"role": "user", "content": payload.message}]},
        config=config
    )

    last_message = result["messages"][-1].content

    return ChatResponse(
        response=last_message,
        session_id=payload.session_id
    )