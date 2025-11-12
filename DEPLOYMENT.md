# Chrome Web Store 배포 가이드

## 사전 준비

### 1. 개발자 계정 등록
- [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole)에 접속
- Google 계정으로 로그인
- **일회성 등록 비용 $5** 지불 필요

### 2. 확장 프로그램 패키징
```bash
cd extension
zip -r notion-pdf-optimizer.zip . -x "*.DS_Store" -x "__MACOSX"
```

## Chrome Web Store 등록 절차

### 1. 새 항목 추가
1. [Developer Dashboard](https://chrome.google.com/webstore/devconsole)에서 **"새 항목"** 클릭
2. `notion-pdf-optimizer.zip` 파일 업로드

### 2. 스토어 등록정보 작성

#### 기본 정보
- **이름**: Notion PDF Optimizer
- **요약**: 노션 페이지를 여러 확대 비율로 PDF 미리보기
- **카테고리**: 생산성
- **언어**: 한국어

#### 상세 설명
```
Notion PDF Optimizer는 노션 페이지를 PDF로 내보낼 때 최적의 확대 비율을 찾도록 도와주는 확장 프로그램입니다.

🎯 주요 기능
• 3개의 확대 비율을 동시에 미리보기
• 50%~200% 범위에서 자유롭게 비율 설정
• 실시간 PDF 비교 및 다운로드
• 비공개 노션 페이지 지원

✨ 사용 방법
1. 노션 페이지 URL 입력 또는 현재 페이지 자동 감지
2. 원하는 확대 비율 3개 입력 (예: 70%, 90%, 110%)
3. PDF 미리보기 버튼 클릭
4. 여러 비율의 PDF를 동시에 비교
5. 마음에 드는 PDF만 다운로드

⚠️ 주의사항
• 로컬 백엔드 서버(localhost:8000)가 실행 중이어야 합니다
• 비공개 페이지 접근을 위해 Chrome 프로필을 사용합니다
• Chrome을 완전히 종료한 상태에서 사용해주세요

📦 설치 방법
1. GitHub에서 백엔드 다운로드: https://github.com/do-ong22/Notion-PDF-Zoom-ratio-preview
2. 백엔드 설치 및 실행 (README.md 참조)
3. 확장 프로그램 설치

💻 백엔드 설치 (필수)
```bash
# 1. 저장소 클론
git clone https://github.com/do-ong22/Notion-PDF-Zoom-ratio-preview
cd Notion-PDF-Zoom-ratio-preview/backend

# 2. 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. 의존성 설치
pip install -r requirements.txt
playwright install chromium

# 4. 서버 실행
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

서버가 http://localhost:8000 에서 실행되어야 확장 프로그램이 작동합니다.
```

#### 스크린샷 (필수 - 최소 1개)
- 1280x800 또는 640x400 권장
- 확장 프로그램 작동 화면 캡처 필요

#### 아이콘
현재 아이콘이 없으므로 추가해야 합니다:
- 128x128 PNG (필수)
- 48x48 PNG (권장)
- 16x16 PNG (권장)

### 3. 개인정보 보호

#### 권한 설명
- **activeTab**: 현재 노션 페이지 URL을 감지하기 위해 필요
- **storage**: 마지막 사용한 URL을 저장하기 위해 필요
- **tabs**: 비교 페이지를 새 탭에서 열기 위해 필요

#### 단일 목적 설명
"노션 페이지를 여러 확대 비율로 PDF 미리보기하여 최적의 비율을 선택할 수 있도록 돕습니다."

#### 원격 코드 사용 여부
**아니오** - 모든 코드는 확장 프로그램 내에 포함되어 있습니다.

### 4. 배포 옵션
- **공개 범위**: 공개 (또는 미등록)
- **지역**: 전체 지역 또는 한국만

## 로컬 테스트 방법 (배포 전)

### 개발자 모드로 설치
1. Chrome에서 `chrome://extensions` 접속
2. 우측 상단 "개발자 모드" 활성화
3. "압축해제된 확장 프로그램을 로드합니다" 클릭
4. `extension` 폴더 선택

### 테스트 시나리오
1. ✅ 백엔드 서버 실행 확인 (http://localhost:8000)
2. ✅ 노션 페이지에서 확장 프로그램 열기
3. ✅ URL 자동 감지 기능 테스트
4. ✅ 여러 확대 비율 입력 및 PDF 생성
5. ✅ 비교 페이지에서 미리보기 확인
6. ✅ PDF 다운로드 기능 테스트

## 주의사항

### Chrome Web Store 정책
- **명확한 목적**: 확장 프로그램의 단일 목적을 명확히 설명
- **최소 권한**: 필요한 최소한의 권한만 요청
- **개인정보 보호**: 사용자 데이터를 수집/전송하지 않음을 명시

### 현재 제한사항
1. **로컬 백엔드 필수**:
   - 사용자가 직접 백엔드를 실행해야 함
   - Chrome Web Store에서는 이러한 제한이 있는 확장 프로그램의 승인이 어려울 수 있음

2. **대안**:
   - 백엔드를 클라우드에 배포 (AWS, GCP, Heroku 등)
   - 사용자가 자신의 서버 URL을 설정할 수 있도록 옵션 추가

### 권장사항

#### Option 1: 현재 상태로 배포
- "로컬 백엔드 필요"를 명확히 설명
- 기술적 사용자 대상
- 설치 가이드 상세 제공

#### Option 2: 클라우드 배포 (권장)
백엔드를 클라우드에 배포하면 더 많은 사용자가 쉽게 사용 가능:

```bash
# 예: Heroku 배포
heroku create notion-pdf-optimizer
git push heroku main
```

확장 프로그램에서 API URL을 설정 가능하도록 수정:
```javascript
// popup.js
const API_URL = localStorage.getItem('apiUrl') || 'http://localhost:8000/api';
```

## 배포 후

### 모니터링
- 사용자 리뷰 확인
- 오류 리포트 수집
- 업데이트 배포

### 업데이트 방법
1. `manifest.json`의 `version` 증가
2. 변경사항 커밋 및 푸시
3. 새 ZIP 파일 생성
4. Developer Dashboard에서 업데이트 업로드

## 문의

GitHub Issues: https://github.com/do-ong22/Notion-PDF-Zoom-ratio-preview/issues
