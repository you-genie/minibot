"""
Minibot Backend API Server
FastAPI를 사용한 백엔드 서버
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from routers import settings

app = FastAPI(title="Minibot API", version="0.0.1")

# CORS 설정 - 프론트엔드에서 접근 가능하도록
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # 프론트엔드 개발 서버 주소
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 요청/응답 모델
class Message(BaseModel):
    content: str
    role: str  # "user" or "assistant"


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    message: str
    conversation_id: str


# 헬스 체크 엔드포인트
@app.get("/")
async def root():
    return {"message": "Minibot API Server", "status": "running"}


@app.get("/api/health")
async def health_check():
    return {"status": "healthy"}


# 채팅 엔드포인트
@app.post("/api/chat")
async def chat(request: ChatRequest):
    """
    채팅 메시지를 받아서 응답을 생성합니다.
    """
    # TODO: 실제 AI 모델과 연동
    response_message = f"받은 메시지: {request.message}"
    
    return ChatResponse(
        message=response_message,
        conversation_id=request.conversation_id or "default"
    )


# 대화 기록 조회
@app.get("/api/conversations")
async def get_conversations():
    """
    대화 목록을 반환합니다.
    """
    # TODO: 데이터베이스에서 실제 대화 목록 조회
    return {"conversations": []}


# Settings 라우터 등록
app.include_router(settings.router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

