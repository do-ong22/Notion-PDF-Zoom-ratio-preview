// API 서버 URL (로컬 개발용)
const API_URL = 'http://localhost:8000/api';

// DOM 요소
const pageUrlInput = document.getElementById('pageUrl');
const detectUrlBtn = document.getElementById('detectUrl');
const generateBtn = document.getElementById('generatePdf');
const statusDiv = document.getElementById('status');
const resultsDiv = document.getElementById('results');

// 현재 페이지 URL 감지
detectUrlBtn.addEventListener('click', async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  if (tab.url && tab.url.includes('notion.so')) {
    pageUrlInput.value = tab.url;
    showStatus('현재 노션 페이지가 감지되었습니다.', 'success');
  } else {
    showStatus('노션 페이지가 아닙니다. URL을 직접 입력해주세요.', 'error');
  }
});

// PDF 생성
generateBtn.addEventListener('click', async () => {
  const pageUrl = pageUrlInput.value.trim();

  if (!pageUrl) {
    showStatus('페이지 URL을 입력해주세요.', 'error');
    return;
  }

  // 입력된 확대 비율 가져오기
  const scaleInputs = document.querySelectorAll('.scale-value');
  const scales = Array.from(scaleInputs)
    .map(input => parseInt(input.value))
    .filter(value => !isNaN(value) && value >= 50 && value <= 200);

  if (scales.length === 0) {
    showStatus('최소 하나의 유효한 확대 비율을 입력해주세요 (50-200%).', 'error');
    return;
  }

  // 버튼 비활성화
  generateBtn.disabled = true;
  generateBtn.textContent = 'PDF 생성 중...';
  showStatus(`${scales.length}개의 PDF를 생성하고 있습니다...`, 'loading');
  resultsDiv.innerHTML = '';

  try {
    const response = await fetch(`${API_URL}/generate-pdfs`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        notion_page_url: pageUrl,
        notion_token: 'dummy',  // 공개 페이지는 토큰 불필요
        scales: scales
      })
    });

    if (!response.ok) {
      throw new Error(`서버 오류: ${response.status}`);
    }

    const result = await response.json();

    if (result.success) {
      showStatus(`✅ ${result.pdfs.length}개의 PDF가 생성되었습니다! 새 탭에서 열립니다...`, 'success');

      // 비교 페이지를 새 탭에서 열기
      const pdfsParam = encodeURIComponent(JSON.stringify(result.pdfs));
      const compareUrl = chrome.runtime.getURL(`compare.html?pdfs=${pdfsParam}`);
      chrome.tabs.create({ url: compareUrl });
    } else {
      throw new Error(result.message || 'PDF 생성 실패');
    }

  } catch (error) {
    console.error('Error:', error);
    showStatus(`❌ 오류: ${error.message}`, 'error');
  } finally {
    generateBtn.disabled = false;
    generateBtn.textContent = 'PDF 생성';
  }
});

// 상태 메시지 표시
function showStatus(message, type) {
  statusDiv.textContent = message;
  statusDiv.className = `status show ${type}`;
}

// 결과 표시
function displayResults(pdfs) {
  resultsDiv.innerHTML = '';

  pdfs.forEach(pdf => {
    const item = document.createElement('div');
    item.className = 'pdf-item';

    const info = document.createElement('div');
    info.className = 'pdf-info';
    info.innerHTML = `
      <div class="pdf-scale">${pdf.scale}% 확대</div>
      <div class="pdf-pages">${pdf.page_count} 페이지</div>
    `;

    const downloadLink = document.createElement('a');
    downloadLink.className = 'download-btn';
    downloadLink.textContent = '다운로드';
    downloadLink.href = `${API_URL}/download-pdf?filename=${encodeURIComponent(pdf.file_path.split('/').pop())}`;
    downloadLink.target = '_blank';

    item.appendChild(info);
    item.appendChild(downloadLink);
    resultsDiv.appendChild(item);
  });
}

// 페이지 로드 시 저장된 URL 불러오기
window.addEventListener('DOMContentLoaded', () => {
  chrome.storage.local.get(['lastUrl'], (result) => {
    if (result.lastUrl) {
      pageUrlInput.value = result.lastUrl;
    }
  });

  // URL 변경 시 저장
  pageUrlInput.addEventListener('change', () => {
    chrome.storage.local.set({ lastUrl: pageUrlInput.value });
  });
});
