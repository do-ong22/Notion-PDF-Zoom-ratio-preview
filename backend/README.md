# Notion PDF Optimizer - Backend

노션 PDF 최적화 도구의 백엔드 API 서버입니다.

## 기능

- 노션 API를 통한 페이지 정보 조회
- Playwright를 사용한 여러 확대 비율의 PDF 생성
- 크롬 확장 프로그램과 연동

## 설치

### 1. Python 의존성 설치

```bash
pip install -r requirements.txt
```

### 2. Playwright 브라우저 설치

```bash
playwright install chromium
```

### 3. 환경 변수 설정

```bash
cp .env.example .env
```

## 실행

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

서버가 실행되면 다음 URL에서 확인 가능합니다:
- API 문서: http://localhost:8000/docs
- 헬스체크: http://localhost:8000/health

## API 엔드포인트

### GET /health
헬스체크 엔드포인트

### POST /api/generate-pdfs
여러 확대 비율로 PDF 생성

**Request Body:**
```json
{
  "notion_page_url": "https://notion.so/...",
  "notion_token": "secret_xxx...",
  "scales": [80, 90, 100, 110, 120]
}
```

**Response:**
```json
{
  "success": true,
  "message": "PDFs generated successfully",
  "pdfs": [
    {
      "scale": 100,
      "file_path": "output/notion_page_scale_100.pdf",
      "page_count": 5
    }
  ]
}
```

### GET /api/notion-page-info
노션 페이지 정보 조회

**Query Parameters:**
- `page_url`: 노션 페이지 URL
- `token`: 노션 API 토큰

## 프로젝트 구조

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 앱 진입점
│   ├── api/
│   │   └── routes.py        # API 엔드포인트
│   ├── services/
│   │   ├── notion_service.py    # 노션 API 연동
│   │   └── pdf_service.py       # PDF 생성
│   └── models/
│       └── schemas.py       # Pydantic 모델
├── requirements.txt
└── .env.example
```

## 개발

### 의존성 추가

```bash
pip install <package-name>
pip freeze > requirements.txt
```

### 코드 스타일

- Python 3.10+
- Type hints 사용
- Docstring 작성 (Google 스타일)
