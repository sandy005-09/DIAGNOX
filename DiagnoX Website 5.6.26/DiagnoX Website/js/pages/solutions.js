// Page-specific JS: /js/pages/solutions.js

function sw(groupId, panelId, btn) {
  const tabType = btn.classList.contains('tab1') ? 'tab1' : 'tab';
  const panelType = btn.classList.contains('tab1') ? 'panel1' : 'panel';
  
  // Remove 'on' class from all tabs in this group
  document.querySelectorAll('#' + groupId + ' .' + tabType).forEach(b => b.classList.remove('on'));
  btn.classList.add('on');
  
  // Get group number (1 or 2)
  const group = panelId.slice(-1);
  
  // Remove 'on' class from all panels in this group
  document.querySelectorAll('.' + panelType + '[id$="' + group + '"]').forEach(p => p.classList.remove('on'));
  
  // Add 'on' class to selected panel
  const panel = document.getElementById(panelId);
  if (panel) {
    panel.classList.add('on');
  }
}

function handleHash() {
  const hash = window.location.hash;
  if (!hash) return;
  const id = hash.substring(1);
  if (['a1', 'b1', 'c1', 'a2', 'b2', 'c2', 'd2', 'e2'].includes(id)) {
    const btn = document.querySelector(`button[onclick*="'${id}'"]`);
    if (btn) {
      btn.click();
      const targetEl = document.getElementById(id);
      if (targetEl) {
        setTimeout(() => {
          const offset = 120;
          const elementPosition = targetEl.getBoundingClientRect().top + window.scrollY;
          window.scrollTo({
            top: elementPosition - offset,
            behavior: 'smooth'
          });
        }, 100);
      }
    }
  }
}

// Expose sw globally for HTML onclick triggers
window.sw = sw;

window.addEventListener('hashchange', handleHash);
window.addEventListener('DOMContentLoaded', handleHash);
if (document.readyState === 'complete' || document.readyState === 'interactive') {
  handleHash();
}
