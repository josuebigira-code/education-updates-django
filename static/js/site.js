// ═══════════════════════════════════════════════════════════════
// EduUpdates Rwanda – public site scripts
// ═══════════════════════════════════════════════════════════════

// ── THEME ──
function applyTheme() {
  const theme = document.documentElement.getAttribute('data-theme') || 'light';
  const s = document.getElementById('thSun'), m = document.getElementById('thMoon');
  if (s) s.style.display = theme === 'dark' ? 'block' : 'none';
  if (m) m.style.display = theme === 'light' ? 'block' : 'none';
}
function toggleTheme() {
  const cur = document.documentElement.getAttribute('data-theme') || 'light';
  const next = cur === 'light' ? 'dark' : 'light';
  document.documentElement.setAttribute('data-theme', next);
  try { localStorage.setItem('edu_theme', next); } catch (e) {}
  applyTheme();
}

// ── MOBILE NAV ──
function toggleMob() {
  const b = document.getElementById('mobBtn'), n = document.getElementById('mobNav');
  if (b) b.classList.toggle('open');
  if (n) n.classList.toggle('open');
}
function closeMob() {
  const b = document.getElementById('mobBtn'), n = document.getElementById('mobNav');
  if (b) b.classList.remove('open');
  if (n) n.classList.remove('open');
}
window.addEventListener('scroll', () => {
  const h = document.getElementById('siteHdr');
  if (h) h.classList.toggle('scrolled', scrollY > 30);
}, { passive: true });

// ── COUNTERS ──
function startCounters() {
  document.querySelectorAll('.counter').forEach(el => {
    const target = parseInt(String(el.dataset.target || '0').replace(/,/g, ''), 10) || 0;
    let current = 0;
    const step = Math.max(1, Math.ceil(target / 60));
    const timer = setInterval(() => {
      current = Math.min(current + step, target);
      el.textContent = target >= 1000
        ? (current / 1000).toFixed(current < target ? 1 : 0) + 'K'
        : current;
      if (current >= target) clearInterval(timer);
    }, 25);
  });
}

// ── HELPERS ──
const g = id => document.getElementById(id);
function esc(s) {
  return String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}
function toast(msg, type = 'info') {
  const el = g('toast'); if (!el) return;
  el.innerHTML = `<span>${type === 'success' ? '✓' : type === 'error' ? '✕' : 'ℹ'}</span>${esc(msg)}`;
  el.className = `show ${type}`;
  setTimeout(() => el.className = '', 3500);
}

// ── YOUTUBE PLAYER ──
function openYt(ytId, title) {
  if (!ytId) return;
  const ov = document.createElement('div');
  ov.style.cssText = 'position:fixed;inset:0;background:rgba(0,0,0,.9);z-index:9000;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:16px;padding:20px;cursor:pointer';
  ov.innerHTML = `<div style="width:100%;max-width:860px;background:#000;border-radius:16px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.8);cursor:default" onclick="event.stopPropagation()">
    <div style="background:#0f172a;padding:13px 18px;display:flex;justify-content:space-between;align-items:center;gap:12px">
      <span style="color:#fff;font-size:14px;font-weight:600;font-family:var(--body)">${esc(title)}</span>
      <button style="background:rgba(255,255,255,.1);border:none;color:#fff;width:32px;height:32px;border-radius:8px;font-size:18px;cursor:pointer;display:flex;align-items:center;justify-content:center;flex-shrink:0" onclick="this.closest('div').parentElement.parentElement.remove()">×</button>
    </div>
    <iframe src="https://www.youtube.com/embed/${encodeURIComponent(ytId)}?autoplay=1&rel=0" width="100%" height="480" frameborder="0" allow="accelerometer;autoplay;encrypted-media;picture-in-picture" allowfullscreen></iframe>
  </div>
  <p style="color:rgba(255,255,255,.45);font-size:12px;font-family:var(--body)">Click outside to close</p>`;
  ov.onclick = e => { if (e.target === ov) ov.remove(); };
  document.body.appendChild(ov);
}

// ── PDF MODAL ──
function openPdf(url, title) {
  if (!url) return;
  g('pdfTitle').textContent = title || 'Document';
  g('pdfFrame').src = url;
  g('pdfDlBtn').href = url;
  g('pdfDlBtn').download = title || 'document';
  g('pdfModal').classList.add('open');
}
function closePdf() {
  g('pdfModal').classList.remove('open');
  g('pdfFrame').src = '';
}

// ── GALLERY LIGHTBOX ──
let lbItems = [], lbIdx = 0;
function loadGalleryData() {
  const el = g('gallery-data');
  if (!el) return [];
  try { return JSON.parse(el.textContent) || []; } catch (e) { return []; }
}
function renderLightbox() {
  const item = lbItems[lbIdx]; if (!item) return;
  const el = g('lightbox'), img = g('lbImg'), cap = g('lbCap'), ctr = g('lbCounter');
  if (!el) return;
  if (item.image) {
    img.src = item.image; img.alt = item.label || ''; img.style.display = 'block';
    let pb = el.querySelector('.lb-prev-bg'); if (pb) pb.style.display = 'none';
  } else {
    img.style.display = 'none';
    let pb = el.querySelector('.lb-prev-bg');
    if (!pb) { pb = document.createElement('div'); pb.className = 'lb-prev-bg'; img.after(pb); }
    pb.style.cssText = `width:min(400px,80vw);height:min(300px,60vw);border-radius:16px;background:${item.bg || '#1e293b'};display:flex;align-items:center;justify-content:center;font-size:64px`;
    pb.textContent = '🖼';
  }
  cap.textContent = `${item.label || ''}${item.caption ? ' · ' + item.caption : ''}`;
  ctr.textContent = `${lbIdx + 1} / ${lbItems.length}`;
  el.classList.add('open');
}
function openLightbox(idx) {
  lbItems = loadGalleryData();
  if (!lbItems.length) return;
  lbIdx = idx;
  renderLightbox();
}
function lbNav(dir) {
  if (!lbItems.length) return;
  lbIdx = (lbIdx + dir + lbItems.length) % lbItems.length;
  renderLightbox();
}
function closeLightbox() {
  const el = g('lightbox'); if (el) el.classList.remove('open');
}
document.addEventListener('keydown', e => {
  const lb = g('lightbox');
  if (!lb || !lb.classList.contains('open')) return;
  if (e.key === 'ArrowRight') lbNav(1);
  else if (e.key === 'ArrowLeft') lbNav(-1);
  else if (e.key === 'Escape') closeLightbox();
});

// ── BOOT ──
document.addEventListener('DOMContentLoaded', () => {
  applyTheme();
  startCounters();
});
