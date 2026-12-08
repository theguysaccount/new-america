(function() {
  const params = new URLSearchParams(window.location.search);
  const forced = params.get('theme');
  const saved = localStorage.getItem('na-theme');
  const preferDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  const theme = (forced === 'dark' || forced === 'light') ? forced : (saved || (preferDark ? 'dark' : 'light'));
  document.documentElement.setAttribute('data-theme', theme);
  window.toggleTheme = function() {
    const cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', cur);
    localStorage.setItem('na-theme', cur);
    const lbl = document.getElementById('theme-label');
    if (lbl) lbl.textContent = cur === 'dark' ? 'Light' : 'Dark';
  };
  document.addEventListener('DOMContentLoaded', function() {
    const cur = document.documentElement.getAttribute('data-theme');
    const lbl = document.getElementById('theme-label');
    if (lbl) lbl.textContent = cur === 'dark' ? 'Light' : 'Dark';
  });
})();
