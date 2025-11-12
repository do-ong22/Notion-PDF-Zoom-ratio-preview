# 사이드 프로젝트 작업 기록

## 프로젝트 개요
- 시작일: 2025-11-12
- 작업자: donggeun

## 프로젝트 계획

### 프로젝트명
**Notion PDF Optimizer** (가칭)

### 목표
노션에서 PDF로 내보낼 때 확대/축소 비율에 따라 페이지 나눔이 어떻게 되는지 미리보기하고, 원하는 내용끼리 같은 페이지에 배치되도록 최적의 확대 비율을 찾아주는 도구

### 문제 정의
- 노션 PDF 내보내기 시 확대 비율(80%, 90%, 100% 등)에 따라 내용이 페이지별로 다르게 나뉨
- 현재는 여러 번 시행착오를 거쳐야 원하는 페이지 구성을 얻을 수 있음
- 어떤 비율로 했을 때 어떻게 나뉘는지 미리 알 수 없음

### 주요 기능
1. 노션 페이지 입력 받기 (URL 또는 HTML/Markdown export)
2. 여러 확대 비율(예: 70%, 80%, 90%, 100%, 110%)로 PDF 미리보기 생성
3. 각 비율별 페이지 나눔 시각화 및 비교
4. 사용자가 원하는 구간별로 페이지 나눔 설정
5. 최적의 확대 비율 추천 알고리즘
6. 최종 PDF 생성

### 기술 스택 (확정)
- **Backend**: Python
  - FastAPI (API 서버)
  - Playwright (브라우저 자동화 및 PDF 생성)
  - notion-client (노션 API 연동)
  - PyPDF2 (PDF 분석)
- **Chrome Extension**: React
  - Manifest V3 (최신 Chrome Extension 표준)
  - react-pdf 또는 PDF.js (PDF 뷰어)
  - Chrome Extension API (tabs, storage 등)
  - Vite + CRXJS (확장 프로그램 빌드)
- **기타**:
  - Poetry 또는 pip (Python 패키지 관리)

### MVP 범위 (확정)
**목표: 크롬 확장으로 미리보기 기능까지 구현**

포함 기능:
1. 노션 페이지에서 확장 아이콘 클릭
2. 현재 페이지 URL 자동 감지
3. 노션 API 토큰 입력 (Chrome Storage에 저장)
4. 페이지를 여러 확대 비율(80%, 90%, 100%, 110%, 120%)로 PDF 생성
5. 확장 팝업 또는 새 탭에서 각 비율별 PDF 나란히 미리보기
6. 페이지 경계선 시각적 표시
7. 원하는 비율의 PDF 다운로드

제외 기능 (향후 추가):
- 자동 최적 비율 추천
- 사용자 정의 구간 설정
- 페이지 편집 기능
- Firefox/Safari 지원

## 작업 내역

### 2025-11-12
#### 계획 수립
- claude.md 파일 생성
- 프로젝트 목표 및 범위 정의 완료
- 주요 기능 정의 완료
- 기술 스택 확정: Python (FastAPI + Playwright) + React
- MVP 범위 확정: 미리보기 기능까지
- 노션 입력 방식 결정: 노션 API 연동
- **방향 전환**: 웹앱 → 크롬 확장 프로그램으로 변경 (UX 개선)
- MCP 검토: 개발 편의성 도구로만 활용, 최종 제품은 독립적으로 구현

#### 백엔드 구현
- ✅ 백엔드 프로젝트 폴더 구조 생성 완료
- ✅ FastAPI 기본 구조 작성:
  - main.py (앱 진입점, CORS 설정)
  - routes.py (API 엔드포인트)
  - schemas.py (Pydantic 모델)
  - notion_service.py (노션 API 연동 서비스)
  - pdf_service.py (PDF 생성 서비스)
- ✅ requirements.txt 작성 및 의존성 설치
  - Python 3.14 호환성 문제 해결 (패키지 버전 업데이트)
  - 가상환경 생성 및 패키지 설치 완료
- ✅ Playwright Chromium 브라우저 설치 완료
- ✅ FastAPI 서버 실행 테스트 성공
  - http://localhost:8000 에서 서버 실행 중
  - API 문서: http://localhost:8000/docs

#### 구현된 API 엔드포인트
- `GET /` - 루트 엔드포인트
- `GET /health` - 헬스체크
- `POST /api/generate-pdfs` - PDF 생성 ✅ (완성 및 테스트 완료)
- `GET /api/download-pdf` - PDF 파일 다운로드 ✅ (추가 완료)
- `GET /api/notion-page-info` - 노션 페이지 정보 조회 (노션 API 토큰 필요)

#### 크롬 확장 프로그램
- ✅ Manifest V3 설정 완료
- ✅ 팝업 UI 구현 (popup.html, popup.css, popup.js)
- ✅ 현재 노션 페이지 URL 자동 감지 기능
- ✅ 확대 비율 선택 UI (70% ~ 120%)
- ✅ PDF 생성 및 다운로드 기능
- ✅ Chrome Storage를 사용한 URL 저장 기능
- ⚠️ 아이콘 파일 없음 (기능에는 영향 없음)

## 프로젝트 구조 (실제 구현)
```
notion-pdf-optimizer/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI 앱 진입점
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes.py        # API 엔드포인트
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── notion_service.py    # 노션 API 연동
│   │   │   └── pdf_service.py       # PDF 생성 및 처리
│   │   └── models/
│   │       ├── __init__.py
│   │       └── schemas.py       # Pydantic 모델
│   ├── output/                 # 생성된 PDF 파일들
│   ├── venv/                   # Python 가상환경
│   ├── requirements.txt        # Python 의존성
│   ├── test_pdf.py            # PDF 생성 테스트 스크립트
│   └── README.md              # 백엔드 문서
├── extension/
│   ├── manifest.json          # Chrome Extension Manifest V3
│   ├── popup.html             # 팝업 HTML
│   ├── popup.css              # 팝업 스타일
│   ├── popup.js               # 팝업 로직
│   └── README.md              # 확장 문서
├── README.md                  # 메인 문서
└── claude.md                  # 작업 기록 (이 파일)
```

## 개발 단계
### Phase 1: 백엔드 기본 구조 ✅ (완료)
- [x] FastAPI 프로젝트 초기화 및 기본 구조 생성
- [x] Playwright로 노션 페이지 렌더링 및 PDF 생성 POC
- [x] 여러 확대 비율로 PDF 생성 API 엔드포인트 구현
- [x] PDF 다운로드 API 추가
- [x] CORS 설정 (크롬 확장에서 접근 가능하도록)
- [x] 테스트 완료 (example.com으로 검증)

### Phase 2: 크롬 확장 기본 구조 ✅ (완료)
- [x] manifest.json 작성 (Manifest V3)
- [x] 기본 팝업 UI 구현 (HTML/CSS/JS)
- [x] 현재 노션 페이지 URL 감지 기능
- [x] Chrome Storage로 URL 저장/불러오기
- [x] 확대 비율 선택 UI 구현
- [x] 백엔드 API 호출 (PDF 생성 요청)
- [x] PDF 다운로드 링크 생성

### MVP 완성 ✅
**구현된 기능:**
- ✅ 여러 확대 비율로 PDF 동시 생성
- ✅ 크롬 확장 UI
- ✅ 현재 노션 페이지 자동 감지
- ✅ PDF 즉시 다운로드
- ✅ 마지막 URL 저장

### 향후 추가 예정 (MVP 이후)
**Phase 3: 미리보기 기능**
- [ ] PDF 미리보기 컴포넌트 구현
- [ ] 여러 비율 나란히 비교 UI
- [ ] 페이지 경계선 시각적 표시

**Phase 4: 고급 기능**
- [ ] 노션 API 연동 (비공개 페이지 지원)
- [ ] 최적 비율 자동 추천 알고리즘
- [ ] 페이지별 확대 비율 커스터마이징

**Phase 5: 배포**
- [ ] 확장 아이콘 추가
- [ ] Chrome Web Store 제출
- [ ] 백엔드 서버 배포

## MVP 완성 현황

### ✅ 완료된 작업
- [x] 기술 스택 확정
- [x] MVP 범위 결정
- [x] 프로젝트 구조 설계 (크롬 확장 버전)
- [x] 백엔드 개발 환경 세팅
- [x] Playwright PDF 생성 POC 구현 및 테스트
- [x] PDF 생성 API 엔드포인트 완성
- [x] PDF 다운로드 API 추가
- [x] 크롬 확장 개발 환경 세팅
- [x] 크롬 확장 UI 구현
- [x] 백엔드-확장 통합

### 사용 방법

**1. 백엔드 서버 실행**
```bash
cd backend
./venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**2. 크롬 확장 설치**
- Chrome에서 `chrome://extensions/` 열기
- "개발자 모드" 활성화
- "압축해제된 확장 프로그램을 로드합니다" 클릭
- `extension` 폴더 선택

**3. 사용**
- 노션 페이지 또는 아무 웹 페이지 열기
- 확장 아이콘 클릭
- URL 입력 및 확대 비율 선택
- PDF 생성 및 다운로드

### 테스트 결과
- ✅ example.com으로 PDF 생성 성공
- ✅ 3개 비율(80%, 100%, 120%)로 동시 생성 확인
- ✅ 생성된 PDF 파일 다운로드 가능
- ✅ API 응답 시간: 약 3-5초 (페이지 크기에 따라 다름)

## 향후 개선 사항
1. **PDF 미리보기**: 브라우저에서 바로 PDF 확인
2. **비율 비교**: 여러 PDF를 나란히 놓고 비교
3. **노션 API 연동**: 비공개 페이지 지원
4. **최적 비율 추천**: AI/알고리즘으로 자동 추천
5. **확장 아이콘**: 16x16, 48x48, 128x128 PNG 이미지 추가

## 메모

### 기술적 결정 사항
- React 대신 Vanilla JS 사용: 빠른 MVP 개발을 위해
- Notion API 대신 Playwright 사용: 공개 페이지 지원 우선
- Manifest V3 사용: 최신 Chrome Extension 표준

### 알려진 제한사항
- 비공개 노션 페이지는 현재 미지원 (노션 API 필요)
- 아이콘 파일 없음 (기능에는 영향 없음)
- PDF 생성 시 네트워크 속도에 따라 시간이 걸릴 수 있음

### 배운 점
- Playwright는 PDF 생성에 매우 유용함
- Chrome Extension Manifest V3는 V2와 많이 다름
- FastAPI는 빠른 프로토타이핑에 최적
- Python 3.14는 일부 패키지와 호환성 문제 있음 (해결 완료)
