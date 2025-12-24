# Minibot Frontend

Svelte로 만든 챗봇 애플리케이션의 프론트엔드입니다.

## 기능

- 다크모드 UI
- 좌측 사이드바 (닫기/열기 가능)
- 채팅 인터페이스
- 반응형 디자인

## 개발 시작하기

```bash
# 의존성 설치
npm install

# 개발 서버 실행
npm run dev

# 빌드
npm run build

# 빌드 미리보기
npm run preview
```

## 기술 스택

- Svelte
- TypeScript
- Vite

## API 연동

프론트엔드는 백엔드 API(`http://localhost:8000`)와 통신합니다.
Vite 개발 서버의 프록시 설정을 통해 `/api` 경로로 요청이 백엔드로 전달됩니다.

