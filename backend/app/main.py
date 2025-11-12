from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes

app = FastAPI(
    title="Notion PDF Optimizer API",
    description="노션 PDF 최적화를 위한 백엔드 API",
    version="0.1.0"
)

# CORS 설정 (크롬 확장에서 접근 가능하도록)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 특정 오리진만 허용
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(routes.router, prefix="/api", tags=["pdf"])


@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "Notion PDF Optimizer API",
        "version": "0.1.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """헬스체크 엔드포인트"""
    return {
        "status": "healthy",
        "message": "API is running"
    }
