(() => {
  document.querySelectorAll('.current-year').forEach(el => { el.textContent = new Date().getFullYear(); });
  const menus = [...document.querySelectorAll('.corner-menu-details')];
  menus.forEach(details => {
    details.querySelectorAll('a').forEach(link => link.addEventListener('click', () => { details.open = false; }));
  });
  document.addEventListener('click', event => {
    menus.forEach(details => { if (details.open && !details.contains(event.target)) details.open = false; });
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') menus.forEach(details => { if (details.open) { details.open=false; details.querySelector('summary')?.focus(); } });
  });
})();
