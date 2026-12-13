// Run in the head so the first paint and hero request use the selected theme.
(() => {
  const key = 'its_theme';
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  const root = document.documentElement;
  let preference;

  function apply() {
    const theme = preference || (system.matches ? 'dark' : 'light');
    const dark = theme === 'dark';
    root.dataset.theme = theme;
    document.querySelectorAll('.theme-toggle').forEach(button => {
      button.setAttribute('aria-pressed', String(dark));
      button.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
    });
  }

  function restore() {
    try {
      const value = localStorage.getItem(key);
      preference = value === 'light' || value === 'dark' ? value : null;
    } catch { /* Keep the in-page choice if storage is blocked. */ }
    apply();
  }

  restore();
  document.addEventListener('DOMContentLoaded', apply, {once: true});
  document.addEventListener('click', event => {
    if (!event.target.closest('.theme-toggle')) return;
    preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
    apply();
    try { localStorage.setItem(key, preference); } catch { /* Storage is optional. */ }
  });
  system.addEventListener('change', apply);
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) restore();
  });
  window.addEventListener('pageshow', event => {
    if (event.persisted) restore();
  });
})();
