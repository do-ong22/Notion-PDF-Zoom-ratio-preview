from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
import traceback
from app.models.schemas import (
    PDFGenerationRequest,
    PDFGenerationResponse,
    NotionPageInfo
)
from app.services.notion_service import NotionService
from app.services.pdf_service import PDFService

router = APIRouter()


@router.post("/generate-pdfs", response_model=PDFGenerationResponse)
async def generate_pdfs(request: PDFGenerationRequest):
    """
    여러 확대 비율로 노션 페이지의 PDF를 생성합니다.

    Args:
        request: PDF 생성 요청 (노션 URL, 토큰, 확대 비율 목록)

    Returns:
        생성된 PDF 정보 목록
    """
    try:
        print(f"[DEBUG] Received request: {request}")
        # PDF 서비스 초기화
        pdf_service = PDFService(output_dir="output")

        # 여러 확대 비율로 PDF 생성
        pdfs = await pdf_service.generate_multiple_pdfs(
            page_url=request.notion_page_url,
            scales=request.scales
        )

        return PDFGenerationResponse(
            success=True,
            message=f"Successfully generated {len(pdfs)} PDFs",
            pdfs=pdfs
        )
    except Exception as e:
        print(f"[ERROR] Exception occurred: {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/download-pdf")
async def download_pdf(filename: str, download: bool = False):
    """
    생성된 PDF 파일을 다운로드하거나 미리보기합니다.

    Args:
        filename: PDF 파일명 (예: notion_page_scale_100.pdf)
        download: True면 다운로드, False면 미리보기 (inline)

    Returns:
        PDF 파일
    """
    try:
        file_path = Path("output") / filename

        if not file_path.exists():
            raise HTTPException(status_code=404, detail=f"File {filename} not found")

        # download=True일 때만 attachment로, 아니면 inline으로 제공
        headers = {}
        if download:
            headers["Content-Disposition"] = f'attachment; filename="{filename}"'
        else:
            headers["Content-Disposition"] = f'inline; filename="{filename}"'

        return FileResponse(
            path=str(file_path),
            media_type="application/pdf",
            filename=filename,
            headers=headers
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/notion-page-info")
async def get_notion_page_info(page_url: str, token: str):
    """
    노션 페이지 정보를 가져옵니다.

    Args:
        page_url: 노션 페이지 URL
        token: 노션 API 토큰

    Returns:
        페이지 정보 (ID, 제목, URL)
    """
    try:
        notion_service = NotionService(token)
        page_info = await notion_service.get_page_info(page_url)
        return page_info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
