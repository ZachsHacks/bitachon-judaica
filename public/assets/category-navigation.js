(() => {
  const menu=document.getElementById('section-nav-details');
  if(!menu) return;
  const desktop=window.matchMedia('(min-width:1120px)');
  const setMode=()=>{menu.open=desktop.matches;};
  setMode();
  desktop.addEventListener?.('change',setMode);
  const current=location.pathname==='/'?'/':location.pathname+location.search;
  for(const link of menu.querySelectorAll('a[href]')){
    if(link.getAttribute('href')===current){link.setAttribute('aria-current','page');}
    if(link.getAttribute('href').startsWith('/#')){
      link.addEventListener('click',()=>{if(!desktop.matches)menu.open=false;});
    }
  }
})();
