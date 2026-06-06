// Page-specific JS: /js/pages/industries.js

function switchTab(id, btn) {
  document.querySelectorAll('.industry-section').forEach(s => s.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  const section = document.getElementById('tab-' + id);
  if (section) {
    section.classList.add('active');
  }
  btn.classList.add('active');
}

function handleHash() {
  const hash = window.location.hash;
  if (!hash) return;
  const id = hash.substring(1);
  if (['trucking', 'coldchain', 'passenger', 'construction', 'rental'].includes(id)) {
    const btn = document.querySelector(`button[onclick*="'${id}'"]`);
    if (btn) {
      btn.click();
      const section = document.getElementById('tab-' + id);
      if (section) {
        setTimeout(() => {
          const offset = 120;
          const elementPosition = section.getBoundingClientRect().top + window.scrollY;
          window.scrollTo({
            top: elementPosition - offset,
            behavior: 'smooth'
          });
        }, 100);
      }
    }
  }
}

// Expose switchTab globally for HTML onclick triggers
window.switchTab = switchTab;

window.addEventListener('hashchange', handleHash);
window.addEventListener('DOMContentLoaded', handleHash);
if (document.readyState === 'complete' || document.readyState === 'interactive') {
  handleHash();
}
