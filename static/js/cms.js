// ═══════════════════════════════════════════════════════════════
// EduUpdates CMS scripts
// ═══════════════════════════════════════════════════════════════
function filterRows(query) {
  const q = (query || '').trim().toLowerCase();
  document.querySelectorAll('#rows tr').forEach(tr => {
    if (!tr.dataset.search) return;
    tr.style.display = !q || tr.dataset.search.toLowerCase().includes(q) ? '' : 'none';
  });
}

// Live preview for uploaded images / PDFs in the content form
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('input[type="file"]').forEach(input => {
    input.addEventListener('change', () => {
      const file = input.files && input.files[0];
      if (!file) return;
      if (file.type.startsWith('image/')) {
        let img = input.parentElement.querySelector('.cms-preview');
        if (!img) {
          img = document.createElement('img');
          img.className = 'cms-preview';
          input.parentElement.appendChild(img);
        }
        img.src = URL.createObjectURL(file);
        img.classList.add('show');
      }
    });
  });
});
