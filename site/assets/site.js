(() => {
  document.querySelectorAll('.current-year').forEach(el => { el.textContent = new Date().getFullYear(); });
  // Automatically display a replacement, compressed homepage photo if uploaded.
  const portrait=document.querySelector('[data-hero-portrait]');
  if(portrait){
    const hero=portrait.closest('.hero');
    const files=['homepage.webp','homepage.avif','homepage.jpg','homepage.jpeg','homepage.png'];
    const tryFile=(index)=>{
      if(index>=files.length)return;
      const uri='assets/'+files[index];
      const probe=new Image();
      probe.onload=()=>{portrait.src=uri;portrait.hidden=false;hero?.classList.add('has-portrait');};
      probe.onerror=()=>tryFile(index+1);
      probe.src=uri;
    };
    tryFile(0);
  }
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
