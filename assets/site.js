(() => {
  const buttons = document.querySelectorAll('[data-lang]');
  function selectLanguage(code) {
    const lang = code === 'zh-CN' ? code : 'en';
    document.documentElement.lang = lang;
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.lang === lang)));
  }
  try { selectLanguage(localStorage.getItem('cw-language')); } catch { selectLanguage('en'); }
  for (const button of buttons) {
    button.addEventListener('click', () => {
      selectLanguage(button.dataset.lang);
      try { localStorage.setItem('cw-language', button.dataset.lang); } catch { /* Storage disabled */ }
    });
  }
  document.querySelector('[data-print]')?.addEventListener('click', () => window.print());
  for (const block of document.querySelectorAll('.equation')) {
    if (window.katex) window.katex.render(block.textContent.trim(), block, {displayMode: true});
  }
})();
