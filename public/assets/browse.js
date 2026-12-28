(async () => {
  const groups = {
    shabbos: /shabb|shabbat|yom tov|challah|kiddush|havdalah|candlestick|pesach|passover|sukk|chanuk|hanuk|purim|rosh hash|shofar|menorah|seder|matz|shavuot/i,
    mezuzahs: /mezu[zs]/i,
    jewelry: /jewel|necklace|pendant|earring|bracelet|brooch|bangle|cufflink|\brings?\b/i,
    art: /\bart\b|artwork|painting|print\b|sculpture|canvas|lithograph/i,
    home: /d[eé]cor|wall|plaque|vase|tray|coaster|pillow|homeware|houseware|clock|bowl|frame/i,
    clothing: /apparel|clothing|shirt|hoodie|scarf|scarves|kipp|yarmulke|tote|handbag|\bhats?\b|accessories/i,
    sheitels: /sheitel|sheitl|\bwigs?\b/i,
    baby: /baby|babies|pregnan|maternity|newborn|infant|prenatal/i,
    children: /child|baby|babies|kids?|toddler|newborn|infant|toys?|youth/i,
    personalized: /personali[sz]|monogram|custom|engraved|name plate/i,
    simchas: /wedding|simcha|bridal|bride|groom|chuppah|kallah|chosson|mitzvah|engagement|anniversary/i,
    luxury: /luxur|fine jewelry|diamond|platinum|solid gold/i
  };
  const params = new URLSearchParams(location.search);
  const key = params.get('group');
  const link = [...document.querySelector('#group-labels').content.querySelectorAll('a')]
    .find(a => a.dataset.group === key);
  if (!link || key === 'books') return location.replace('/shop.html');
  document.getElementById('browse-title').textContent = link.textContent;
  document.title = link.textContent + ' | Bitachon Judaica';
  const products = await BJStore._products();
  const list = products.filter(p => {
    if (p.available === false) return false;
    if (key === 'under25') {
      const price = String(p.price || '').trim().match(/^\$?\s*(\d+(?:\.\d{1,2})?)$/);
      return price && +price[1] > 0 && +price[1] < 25;
    }
    return groups[key].test([p.name, p.tagline, ...(p.categories || []), ...(p.tags || [])].join(' '));
  });
  const pages = Math.ceil(list.length / 12);
  const current = Math.max(1, Math.min(pages, parseInt(params.get('page'), 10) || 1));
  const visible = list.slice((current - 1) * 12, current * 12);
  const grid = document.getElementById('products');
  grid.innerHTML = visible.map((p,i) => BJStore.card(p,i)).join('') ||
    '<p class="empty">No pieces to show right now. <a class="collection-link" href="/contact.html">Tell us what you’re looking for</a></p>';
  grid.querySelectorAll('.prod').forEach(card => card.onclick = () => BJStore.open(visible[card.dataset.i]));
  if (pages < 2) return;
  const nav = document.getElementById('pages');
  function add(n, label) {
    const a = document.createElement('a');
    a.className = 'catchip';
    a.href = link.getAttribute('href') + '&page=' + n;
    a.textContent = label;
    if (n === current) {
      a.classList.add('on');
      a.setAttribute('aria-current','page');
    }
    nav.append(a);
  }
  if (current > 1) add(current - 1, 'Previous');
  for (let i = 1; i <= pages; i++) add(i, i);
  if (current < pages) add(current + 1, 'Next');
})();
