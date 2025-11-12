from pydantic import BaseModel, HttpUrl
from typing import List, Optional


class PDFGenerationRequest(BaseModel):
    """PDF 생성 요청 스키마"""
    notion_page_url: str
    notion_token: str
    scales: List[int] = [80, 90, 100, 110, 120]  # 확대 비율 (%)


class PDFGenerationResponse(BaseModel):
    """PDF 생성 응답 스키마"""
    success: bool
    message: str
    pdfs: Optional[List[dict]] = None  # [{scale: 100, file_path: "...", page_count: 5}, ...]


class NotionPageInfo(BaseModel):
    """노션 페이지 정보"""
    page_id: str
    title: str
    url: str


class HealthResponse(BaseModel):
    """헬스체크 응답"""
    status: str
    message: str
