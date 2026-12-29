(() => {
  const input=document.getElementById('gift-search-box');
  const results=document.getElementById('gift-search-results');
  const catalog=document.getElementById('gift-catalog-default');
  const status=document.getElementById('gift-search-status');
  const grid=document.getElementById('gift-search-grid');
  const more=document.getElementById('gift-search-more');
  const q=(new URLSearchParams(location.search).get('q')||'').trim().slice(0,100);
  if(!q||!input||!results||!catalog||!status||!grid||!more)return;
  input.value=q;
  results.hidden=false;
  status.textContent='Searching the gift catalog…';
  const normalize=t=>String(t).toLowerCase().normalize('NFKD').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const terms=normalize(q).split(/\s+/).filter(Boolean);
  fetch('/assets/gift-search-index.json',{cache:'force-cache'}).then(r=>{if(!r.ok)throw Error('catalog unavailable');return r.json()}).then(items=>{
    let matches=terms.length?items.filter(item=>{const txt=normalize(item.title+' '+item.description+' '+item.seller);return terms.every(t=>txt.includes(t));}):[];
    // First show products with the query in their name.
    matches=matches.map((item,index)=>({item,index,score:terms.filter(t=>normalize(item.title).includes(t)).length})).sort((a,b)=>b.score-a.score||a.index-b.index).map(x=>x.item);
    catalog.hidden=true;
    if(/\b(maternity|nursing|pregnancy|baby|babies|cribs?|strollers?|newborn|infant|car seats?)\b/i.test(q)){
      const note=document.createElement('p');
      const dept=document.createElement('a');dept.href='/maternity-baby.html';dept.className='holiday-all';dept.textContent='Browse Maternity, Nursing & Baby →';
      note.append(dept);results.insertBefore(note,grid);
    }
    if(/\b(mezuzahs?|mezuzot|handmade|artisan)\b/i.test(q)){
      const note=document.createElement('p');
      const dept=document.createElement('a');dept.href='/handmade.html';dept.className='holiday-all';dept.textContent='Browse Handmade Jewish Items & Mezuzahs →';
      note.append(dept);results.insertBefore(note,grid);
    }
    if(/\b(wigs?|sheitels?|sheitlach|sheital?s?)\b/i.test(q)){
      const note=document.createElement('p');
      const dept=document.createElement('a');dept.href='/sheitels.html';dept.className='holiday-all';dept.textContent='Browse Sheitels & Wigs →';
      note.append(dept);results.insertBefore(note,grid);
    }
    status.textContent=matches.length?matches.length+' matching gift'+(matches.length===1?'':'s')+' for “'+q+'”':'No matches for “'+q+'”. Try a shorter word or browse all gifts.';
    let shown=0;
    function render(){
      const batch=matches.slice(shown,shown+16);
      for(const item of batch){
        const article=document.createElement('article');article.className='holiday-item';
        const title=document.createElement('h2');title.textContent=item.title;
        const desc=document.createElement('p');desc.textContent=item.description;
        const link=document.createElement('a');link.href=item.url;link.target='_blank';link.rel=item.affiliate?'sponsored nofollow external noopener':'external noopener';link.textContent='View actual product & price →';
        const seller=document.createElement('small');seller.textContent=item.seller+' · '+(item.affiliate?'Affiliate link':'Direct retailer link (no commission)');
        article.append(title,desc,link,seller);grid.append(article);
      }
      shown+=batch.length;more.hidden=shown>=matches.length;
    }
    render();more.addEventListener('click',render);
  }).catch(()=>{status.textContent='Search is temporarily unavailable. You can still browse the full catalog below.';});
})();
