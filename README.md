# Minibot

챗봇 애플리케이션 프로젝트입니다. 프론트엔드는 Svelte, 백엔드는 Python FastAPI로 구성되어 있습니다.

## 프로젝트 구조

```
minibot/
├── frontend/          # Svelte 프론트엔드
│   ├── src/
│   ├── package.json
│   └── vite.config.ts
├── backend/          # Python FastAPI 백엔드
│   ├── main.py
│   └── requirements.txt
└── README.md
```

## 시작하기

### 프론트엔드 실행

```bash
cd frontend
npm install
npm run dev
```

프론트엔드는 `http://localhost:5173`에서 실행됩니다.

### 백엔드 실행

```bash
cd backend

# 가상 환경 생성 및 활성화 (권장)
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 의존성 설치
pip install -r requirements.txt

# 서버 실행
python main.py
```

백엔드는 `http://localhost:8000`에서 실행됩니다.

## 개발

### 프론트엔드 개발

프론트엔드는 Vite 개발 서버를 사용하며, `/api` 경로로의 요청은 자동으로 백엔드(`http://localhost:8000`)로 프록시됩니다.

### 백엔드 개발

백엔드는 FastAPI를 사용하며, 자동 리로드 기능이 활성화되어 있습니다.

## 기술 스택

### 프론트엔드
- Svelte
- TypeScript
- Vite

### 백엔드
- Python
- FastAPI
- Uvicorn

## API 문서

백엔드 서버가 실행 중일 때 다음 주소에서 API 문서를 확인할 수 있습니다:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
