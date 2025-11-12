from playwright.async_api import async_playwright
from pathlib import Path
import PyPDF2
from typing import List, Dict
import os
from os.path import expanduser


class PDFService:
    """PDF 생성 및 처리 서비스"""

    def __init__(self, output_dir: str = "output"):
        """
        Args:
            output_dir: PDF 파일을 저장할 디렉토리
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    async def generate_pdf_with_scale(
        self,
        page_url: str,
        scale: int,
        output_filename: str
    ) -> str:
        """
        특정 확대 비율로 노션 페이지를 PDF로 생성합니다.

        Args:
            page_url: 노션 페이지 URL
            scale: 확대 비율 (%)
            output_filename: 출력 파일명

        Returns:
            생성된 PDF 파일 경로
        """
        async with async_playwright() as p:
            # Chrome 프로필 경로 (macOS)
            chrome_profile_path = expanduser("~/Library/Application Support/Google/Chrome/Default")

            # 사용자의 Chrome 프로필을 사용해서 브라우저 실행 (로그인 정보 유지)
            context = await p.chromium.launch_persistent_context(
                chrome_profile_path,
                headless=True,  # 백그라운드에서 실행
                args=['--disable-blink-features=AutomationControlled']
            )
            page = context.pages[0] if context.pages else await context.new_page()

            try:
                # 노션 페이지 로드 (타임아웃 증가)
                await page.goto(page_url, wait_until="domcontentloaded", timeout=60000)

                # 노션 페이지가 동적으로 렌더링될 때까지 충분히 대기
                await page.wait_for_timeout(5000)

                # PDF 생성
                output_path = self.output_dir / output_filename
                await page.pdf(
                    path=str(output_path),
                    format="A4",
                    scale=scale / 100,  # Playwright는 0-2 사이의 값을 받음
                    print_background=True,
                    margin={
                        "top": "20px",
                        "right": "20px",
                        "bottom": "20px",
                        "left": "20px"
                    }
                )

                return str(output_path)

            finally:
                await context.close()

    async def generate_multiple_pdfs(
        self,
        page_url: str,
        scales: List[int]
    ) -> List[Dict]:
        """
        여러 확대 비율로 PDF를 생성합니다.

        Args:
            page_url: 노션 페이지 URL
            scales: 확대 비율 목록 (예: [80, 90, 100, 110, 120])

        Returns:
            생성된 PDF 정보 목록
            [{scale: 100, file_path: "...", page_count: 5}, ...]
        """
        results = []

        for scale in scales:
            filename = f"notion_page_scale_{scale}.pdf"
            file_path = await self.generate_pdf_with_scale(
                page_url=page_url,
                scale=scale,
                output_filename=filename
            )

            # PDF 페이지 수 확인
            page_count = self.get_pdf_page_count(file_path)

            results.append({
                "scale": scale,
                "file_path": file_path,
                "page_count": page_count
            })

        return results

    def get_pdf_page_count(self, pdf_path: str) -> int:
        """
        PDF 파일의 페이지 수를 반환합니다.

        Args:
            pdf_path: PDF 파일 경로

        Returns:
            페이지 수
        """
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                return len(pdf_reader.pages)
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return 0

    def cleanup_old_pdfs(self):
        """생성된 PDF 파일들을 정리합니다."""
        for file in self.output_dir.glob("*.pdf"):
            try:
                os.remove(file)
            except Exception as e:
                print(f"Error removing file {file}: {e}")
