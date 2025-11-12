// API 서버 URL
const API_URL = 'http://localhost:8000/api';

// URL 파라미터에서 PDF 정보 가져오기
const urlParams = new URLSearchParams(window.location.search);
const pdfsParam = urlParams.get('pdfs');

if (!pdfsParam) {
  showError('PDF 정보가 없습니다.');
} else {
  try {
    const pdfs = JSON.parse(decodeURIComponent(pdfsParam));
    displayPDFs(pdfs);
  } catch (error) {
    showError('PDF 정보를 불러오는데 실패했습니다: ' + error.message);
  }
}

function displayPDFs(pdfs) {
  const loading = document.getElementById('loading');
  const container = document.getElementById('container');
  const pdfGrid = document.getElementById('pdfGrid');

  // 로딩 숨기기
  loading.style.display = 'none';
  container.style.display = 'block';

  // PDF 아이템 생성
  pdfs.forEach(pdf => {
    const pdfItem = document.createElement('div');
    pdfItem.className = 'pdf-item';

    const filename = pdf.file_path.split('/').pop();
    // 미리보기용 URL (download=false, 기본값)
    const previewUrl = `${API_URL}/download-pdf?filename=${encodeURIComponent(filename)}`;
    
    pdfItem.innerHTML = `
      <div class="pdf-header">
        <div>
          <div class="pdf-title">${pdf.scale}% 확대</div>
          <div class="pdf-info">${pdf.page_count} 페이지</div>
        </div>
      </div>
      <div class="pdf-viewer">
        <iframe src="${previewUrl}#view=FitH"></iframe>
      </div>
    `;

    pdfGrid.appendChild(pdfItem);
  });
}

function showError(message) {
  const loading = document.getElementById('loading');
  const container = document.getElementById('container');

  loading.style.display = 'none';
  container.style.display = 'block';
  container.innerHTML = `<div class="error">${message}</div>`;
}
