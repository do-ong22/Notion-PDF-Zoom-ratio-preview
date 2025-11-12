from notion_client import AsyncClient
from app.models.schemas import NotionPageInfo
import re


class NotionService:
    """노션 API 연동 서비스"""

    def __init__(self, token: str):
        """
        Args:
            token: 노션 API 토큰
        """
        self.client = AsyncClient(auth=token)

    def extract_page_id(self, page_url: str) -> str:
        """
        노션 페이지 URL에서 페이지 ID를 추출합니다.

        예시:
        - https://www.notion.so/My-Page-123abc456def789 -> 123abc456def789
        - https://notion.so/workspace/123abc456def789?v=... -> 123abc456def789

        Args:
            page_url: 노션 페이지 URL

        Returns:
            페이지 ID (32자의 UUID)
        """
        # URL에서 32자의 ID 부분 추출 (하이픈 포함 또는 제외)
        # 노션 ID 형식: 32자 hex (8-4-4-4-12 형식 또는 연속 32자)
        pattern = r'([a-f0-9]{32}|[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})'
        match = re.search(pattern, page_url, re.IGNORECASE)

        if not match:
            raise ValueError(f"Invalid Notion page URL: {page_url}")

        page_id = match.group(1).replace('-', '')
        return page_id

    async def get_page_info(self, page_url: str) -> NotionPageInfo:
        """
        노션 페이지 정보를 가져옵니다.

        Args:
            page_url: 노션 페이지 URL

        Returns:
            페이지 정보 (ID, 제목, URL)
        """
        try:
            page_id = self.extract_page_id(page_url)

            # 페이지 정보 조회
            page = await self.client.pages.retrieve(page_id=page_id)

            # 제목 추출
            title = "Untitled"
            if "properties" in page:
                # 제목 속성 찾기 (일반적으로 'title' 타입)
                for prop_name, prop_value in page["properties"].items():
                    if prop_value.get("type") == "title":
                        title_array = prop_value.get("title", [])
                        if title_array and len(title_array) > 0:
                            title = title_array[0].get("plain_text", "Untitled")
                        break

            return NotionPageInfo(
                page_id=page_id,
                title=title,
                url=page_url
            )

        except Exception as e:
            raise Exception(f"Failed to get Notion page info: {str(e)}")

    async def get_page_content(self, page_id: str) -> dict:
        """
        노션 페이지의 전체 콘텐츠를 가져옵니다.

        Args:
            page_id: 페이지 ID

        Returns:
            페이지 블록 데이터
        """
        try:
            blocks = await self.client.blocks.children.list(block_id=page_id)
            return blocks
        except Exception as e:
            raise Exception(f"Failed to get page content: {str(e)}")
