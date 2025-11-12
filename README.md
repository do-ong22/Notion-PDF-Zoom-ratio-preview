# Notion PDF Optimizer

<img width="399" height="369" alt="image" src="https://github.com/user-attachments/assets/4b9cb53a-7141-4489-a078-7ebc83e519f5" />

<img width="1438" height="809" alt="image" src="https://github.com/user-attachments/assets/328301e0-aa0b-44d3-8468-422b6a77057d" />


노션 페이지를 여러 확대 비율로 PDF 생성하여 최적의 페이지 레이아웃을 찾을 수 있는 도구입니다.

## 문제

노션에서 PDF로 내보낼 때 확대/축소 비율에 따라 페이지 나눔이 달라집니다. 원하는 레이아웃을 얻기 위해 여러 번 시행착오를 거쳐야 하는 불편함이 있습니다.

## 해결책

이 도구는 한 번에 여러 확대 비율을 세 가지로 PDF를 생성하여 비교할 수 있게 해줍니다. 

## 구성

### Backend (Python + FastAPI)
- Playwright를 사용한 웹 페이지 PDF 생성
- 여러 확대 비율로 동시 PDF 생성
- PDF 다운로드 API

### Extension (Chrome Extension)
- 노션 페이지에서 바로 사용 가능
- 간단한 UI로 확대 비율 선택
- 생성된 PDF 즉시 다운로드

## 빠른 시작

### 1. 백엔드 실행

```bash
cd backend

# 가상환경 활성화 (이미 생성됨)
source venv/bin/activate  # macOS/Linux
# 또는
venv\Scripts\activate  # Windows

# 서버 실행
./venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

서버가 http://localhost:8000 에서 실행됩니다.

### 2. 크롬 확장 설치

1. Chrome에서 `chrome://extensions/` 열기
2. "개발자 모드" 활성화
3. "압축해제된 확장 프로그램을 로드합니다" 클릭
4. `extension` 폴더 선택

### 3. 사용

1. 노션 페이지 열기
2. 확장 아이콘 클릭
3. URL 입력 또는 "현재 페이지 감지" 클릭
4. 확대 비율 선택
5. "PDF 생성" 버튼 클릭
6. 생성된 PDF 다운로드

## 기능

✅ **완성된 기능** (MVP):
- 여러 확대 비율로 PDF 생성
- 크롬 확장 프로그램 UI
- PDF 다운로드
- 현재 페이지 자동 감지
- 마지막 URL 저장

⏳ **향후 추가 예정**:
- PDF 미리보기 (페이지 경계 표시)
- 비율별 나란히 비교
- 최적 비율 자동 추천
- 노션 API 연동 (비공개 페이지 지원)

## 프로젝트 구조

```
notion-pdf-optimizer/
├── backend/           # FastAPI 백엔드
│   ├── app/
│   │   ├── api/      # API 엔드포인트
│   │   ├── models/   # Pydantic 스키마
│   │   └── services/ # 비즈니스 로직
│   ├── output/       # 생성된 PDF 파일
│   └── requirements.txt
├── extension/         # Chrome Extension
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.css
│   └── popup.js
└── claude.md         # 개발 일지
```

## 기술 스택

- **Backend**: Python 3.14, FastAPI, Playwright, PyPDF2
- **Extension**: Vanilla JavaScript, Chrome Extension Manifest V3
- **개발 도구**: Uvicorn, Chrome DevTools

## API 엔드포인트

- `POST /api/generate-pdfs` - PDF 생성
- `GET /api/download-pdf?filename=...` - PDF 다운로드
- `GET /health` - 헬스체크

API 문서: http://localhost:8000/docs

## 개발 기록

자세한 개발 과정은 [claude.md](./claude.md)를 참고하세요.

## 라이센스

MIT

## 만든 사람

donggeun + Claude Code
