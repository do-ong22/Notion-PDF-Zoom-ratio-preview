"""
간단한 PDF 생성 테스트 스크립트
"""
import requests
import json

# API 엔드포인트
API_URL = "http://localhost:8000/api/generate-pdfs"

# 테스트 데이터
# 간단한 공개 웹 페이지로 테스트
test_data = {
    "notion_page_url": "https://example.com",  # 간단한 테스트용 페이지
    "notion_token": "dummy_token",  # 일반 웹 페이지는 토큰 불필요
    "scales": [80, 100, 120]  # 3개 비율로 테스트
}

print("PDF 생성 테스트 시작...")
print(f"URL: {test_data['notion_page_url']}")
print(f"확대 비율: {test_data['scales']}")
print()

try:
    # API 호출
    response = requests.post(API_URL, json=test_data, timeout=60)

    # 결과 출력
    if response.status_code == 200:
        result = response.json()
        print("✅ PDF 생성 성공!")
        print(f"메시지: {result['message']}")
        print(f"\n생성된 PDF:")
        for pdf in result['pdfs']:
            print(f"  - 확대 비율: {pdf['scale']}%")
            print(f"    파일 경로: {pdf['file_path']}")
            print(f"    페이지 수: {pdf['page_count']}")
            print()
    else:
        print(f"❌ 오류 발생: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"❌ 테스트 실패: {e}")
