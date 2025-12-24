# Minibot Backend

Python FastAPI를 사용한 백엔드 서버입니다.

## 기능

- RESTful API 엔드포인트
- CORS 설정 (프론트엔드와 통신)
- 채팅 메시지 처리
- 대화 기록 관리

## 개발 시작하기

### 가상 환경 설정 (권장)

```bash
# 가상 환경 생성
python -m venv venv

# 가상 환경 활성화
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 의존성 설치

```bash
pip install -r requirements.txt
```

### 서버 실행

```bash
# 개발 모드로 실행
python main.py

# 또는 uvicorn 직접 사용
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

서버는 `http://localhost:8000`에서 실행됩니다.

## API 엔드포인트

### 헬스 체크
- `GET /` - 루트 엔드포인트
- `GET /api/health` - 헬스 체크

### 채팅
- `POST /api/chat` - 채팅 메시지 전송 및 응답 받기
  - Request Body:
    ```json
    {
      "message": "안녕하세요",
      "conversation_id": "optional-conversation-id"
    }
    ```
  - Response:
    ```json
    {
      "message": "응답 메시지",
      "conversation_id": "conversation-id"
    }
    ```

### 대화 기록
- `GET /api/conversations` - 대화 목록 조회

## 기술 스택

- FastAPI
- Uvicorn
- Pydantic

## 환경 변수

필요한 경우 `.env` 파일을 생성하여 환경 변수를 설정할 수 있습니다.

