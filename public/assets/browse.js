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
  const partnerCollections = {
    mezuzahs: [['Mezuzah Cases', 'mezuzah-cases']],
    jewelry: [['Jewish Jewelry', 'jewish_jewelry']],
    art: [['Jewish Art', 'jewish-art']],
    home: [['Home Décor & Gifts', 'for-the-home'], ['Jewish Kitchen Items', 'jewish-kitchen-items']],
    clothing: [['Clothing', 'jewish-t-shirts-and-apparel'], ['Handbags & Accessories', 'handbags-accessories']],
    baby: [['Jewish Baby Gifts', 'baby-gifts']],
    children: [['Gifts for Children', 'jewish-gifts-for-kids']],
    personalized: [['Personalized Gifts', 'personalized-gifts']],
    simchas: [['Wedding Gifts', 'jewish-wedding-gifts']],
    under25: [['Gifts Under $25', 'under-25']],
    luxury: [['Luxury Gifts Over $100', 'over-100'], ['Designer Mezuzah Cases', 'designer-mezuzah-cases']]
  };
  const featured = partnerCollections[key];
  if (featured) {
    const section = document.createElement('section');
    section.className = 'browse-partner';
    section.innerHTML = '<h2>Explore more ' + BJStore.esc(link.textContent) + '</h2><nav aria-label="Affiliate shopping collections">' +
      featured.map(([label, slug]) => '<a class="holiday-all" href="https://moderntribe.com/collections/' + slug + '?aff=324" target="_blank" rel="sponsored nofollow external noopener">' + BJStore.esc(label) + ' at ModernTribe &rarr;</a>').join('') +
      '</nav><p>Affiliate shopping: purchase directly from the retailer. Bitachon Judaica may earn a commission on qualifying purchases. Check current prices and availability there.</p>';
    document.getElementById('products').before(section);
  }
  // Curated retailer jewelry already in the affiliate catalog. Product availability
  // checked on the seller's public product endpoints; samples are not merchant photos.
  if (key === 'jewelry') {
    const jewelryGroups = {"Personalized Hebrew names & initials":[{"title":"Hebrew Small Initial Link Necklace - (Sterling Silver, Gold-Plated or Two-Tone)","url":"https://moderntribe.com/products/initial-link-necklace-silver-gold-or-two-tone?aff=324","tile":6},{"title":"Hebrew Name Necklace - Sterling Silver or Gold-Plated","url":"https://moderntribe.com/products/hebrew-name-necklace-silver-or-gold?aff=324","tile":4},{"title":"Galia Hebrew Nameplate Necklace - (Sterling Silver, Gold-Plated or Two-Tone)","url":"https://moderntribe.com/products/hebrew-nameplate-necklace-sterling-silver-gold-plated-or-two-tone?aff=324","tile":5},{"title":"Heart Swarovski Crystal Hebrew Name or Initial Necklace - Sterling Silver or Gold-Plated","url":"https://moderntribe.com/products/swarovski-crystal-hebrew-name-or-initial-necklace-sterling-silver-or-gold-plated?aff=324","tile":6},{"title":"Hebrew Name Necklace - 14k Gold","url":"https://moderntribe.com/products/hebrew-name-necklace-14k-gold?aff=324","tile":5},{"title":"Hebrew Initial Necklace - Sterling Silver, Gold-Plated or Rose Gold-Plated","url":"https://moderntribe.com/products/hebrew-initial-necklace-silver-gold-plated-or-rose-gold-plated?aff=324","tile":6},{"title":"Gold-Plated Round Hebrew Initial Necklace","url":"https://moderntribe.com/products/sparkling-golden-hebrew-initial-necklace?aff=324","tile":6},{"title":"Custom Hebrew Name Necklace - 14k Solid Gold, Gold Plated or Sterling Silver","url":"https://moderntribe.com/products/custom-hebrew-name-necklace-gold-vermeil-or-solid-gold?aff=324","tile":5}],"Fine jewelry & diamond accents":[{"title":"Rainbow Heart Star of David Pendant Necklace by MORDEKAI - 14k Gold, Gold Vermeil or Sterling Silver","url":"https://moderntribe.com/products/rainbow-heart-star-of-david-pendant-necklace-by-mordekai-gold-vermeil-or-sterling-silver?aff=324","tile":3},{"title":"Diamond Star of David Stacking Cable Bracelet - (Choice of Colors)","url":"https://moderntribe.com/products/diamond-star-of-david-stacking-cable-bracelets?aff=324","tile":12},{"title":"Star of David and Diamonds Intertwined Necklace by Israel Museum - 14k Gold","url":"https://moderntribe.com/products/star-with-diamonds-necklace-by-israel-museum-14k-gold?aff=324","tile":2},{"title":"Chai Diamond Stacking Cable Bracelets - Rose Gold, Gold, Silver or Black","url":"https://moderntribe.com/products/chai-stacking-cable-bracelets?aff=324","tile":12},{"title":"14k Gold Mini Chai Necklace","url":"https://moderntribe.com/products/mini-chai-necklace-in-14k-yellow-gold?aff=324","tile":7},{"title":"Star of David Necklace by Israel Museum - 14k Gold","url":"https://moderntribe.com/products/14k-gold-star-of-david-necklace-by-israel-museum?aff=324","tile":1}],"Bracelets & earrings":[{"title":"Dreidel Enamel Stud Earrings","url":"https://moderntribe.com/products/dreidel-enamel-stud-earrings?aff=324","tile":9},{"title":"Crystal Menorah Earrings","url":"https://moderntribe.com/products/crystal-menorah-earrings?aff=324","tile":9},{"title":"Glass Beaded Stretch Bracelet - Star of David or Hamsa","url":"https://moderntribe.com/products/glass-beaded-stretch-bracelet-star-of-david-or-hamsa?aff=324","tile":11},{"title":"Dreidel Stud Earrings - Blue Glitter","url":"https://moderntribe.com/products/dreidel-stud-earrings-blue-glitter-or-blue-mirror?aff=324","tile":9},{"title":"Swarovski Star of David Woven Cotton Bracelet - (Choice of Colors)","url":"https://moderntribe.com/products/swarovski-star-of-david-woven-cotton-bracelet-women?aff=324","tile":11},{"title":"Menorah Enamel Stud Earrings","url":"https://moderntribe.com/products/menorah-enamel-stud-earrings?aff=324","tile":9},{"title":"Chutzpah Bracelet - Gold","url":"https://moderntribe.com/products/the-chutzpah-bracelet-gold?aff=324","tile":10},{"title":"Summer Song Madison Star of David Bracelet","url":"https://moderntribe.com/products/summer-song-madison-star-of-david-bracelet?aff=324","tile":10},{"title":"Blue Aventurine Evil Eye Linear Bracelet by Alex and Ani","url":"https://moderntribe.com/products/blue-aventurine-evil-eye-linear-bracelet-by-alex-and-ani?aff=324","tile":10},{"title":"Mahjong Star of David Stretch Bracelet","url":"https://moderntribe.com/products/mahjong-star-of-david-stretch-bracelet?aff=324","tile":11},{"title":"Justice, Justice Shall You Pursue Bracelet - Brass, Copper or Aluminum","url":"https://moderntribe.com/products/justice-justice-shall-you-pursue-bracelet-brass-copper-or-steel?aff=324","tile":10},{"title":"Star of David Beaded Earrings","url":"https://moderntribe.com/products/star-of-david-beaded-earrings-by-twine-and-love?aff=324","tile":8},{"title":"Jewish Gilt Bracelet by Susan Alexandra - Bronze","url":"https://moderntribe.com/products/jewish-gilt-bracelet-by-susan-alexandra-bronze?aff=324","tile":10}],"Meaningful pendants & everyday necklaces":[{"title":"Girls Star of David Rainbow Heart Necklace - White Gold Tone","url":"https://moderntribe.com/products/girls-star-of-david-pendant-necklace-white-gold-tone?aff=324","tile":3},{"title":"Healing Prayer Wheel Necklace by Emily Rosenfeld","url":"https://moderntribe.com/products/healing-prayer-wheel-necklace?aff=324","tile":14},{"title":"Dainty Star of David Necklace - 18k Gold-Plated","url":"https://moderntribe.com/products/dainty-star-of-david-necklace-18k-gold-plated?aff=324","tile":1},{"title":"White Enamel Star of David Necklace with Colorful Hearts","url":"https://moderntribe.com/products/white-enamel-star-of-david-necklace-with-colorful-hearts?aff=324","tile":3},{"title":"Tiny Jewish Star of David Necklace - Sterling Silver or Gold","url":"https://moderntribe.com/products/tiny-jewish-star-of-david-necklace?aff=324","tile":1},{"title":"Jordan Star of David Necklace by Miriam Merenfeld - (Gold-Plated or Sterling Silver)","url":"https://moderntribe.com/products/jordan-star-of-david-necklace-by-miriam-merenfeld-sterling-silver-or-gold-plated?aff=324","tile":1},{"title":"Gathered Treasures Hamsa Necklace by Seeka","url":"https://moderntribe.com/products/gathered-treasures-hamsa-necklace-by-seeka?aff=324","tile":13},{"title":"Watchful Eye Hamsa Necklace in Blue Gold by Seeka","url":"https://moderntribe.com/products/watchful-eye-hamsa-necklace-in-blue-gold-by-seeka?aff=324","tile":13},{"title":"Swirling Silver Judaic Chai Necklace by Seeka","url":"https://moderntribe.com/products/seeka-swirling-silver-judaic-chai-necklace?aff=324","tile":7},{"title":"Fortuna Star of David Diamond Paperclip Necklace by Miriam Merenfeld - (Gold-Plated or Sterling Silver)","url":"https://moderntribe.com/products/fortuna-star-of-david-diamond-paperclip-necklace-by-miriam-merenfeld?aff=324","tile":2},{"title":"Liora Gemstone Beaded Chai Necklace - Blue Sodalite","url":"https://moderntribe.com/products/liora-gemstone-beaded-chai-necklace-blue-sodalite?aff=324","tile":7},{"title":"Small Star of David Hammered Rectangle Necklace - Sterling Silver","url":"https://moderntribe.com/products/small-star-of-david-hammered-rectangle-necklace-sterling-silver?aff=324","tile":0},{"title":"14k Yellow Gold-Plated Star of David Necklace","url":"https://moderntribe.com/products/14k-gold-dipped-star-of-david-necklace?aff=324","tile":1},{"title":"Chai Star of David Necklace by Miriam Merenfeld - (Gold-Plated or Sterling Silver)","url":"https://moderntribe.com/products/chai-star-of-david-necklace-by-miriam-merenfeld-sterling-silver-or-gold-plated?aff=324","tile":7},{"title":"That 70's Star of David Necklace - Sterling Silver","url":"https://moderntribe.com/products/that-70s-star-of-david-necklace-sterling-silver?aff=324","tile":0}]};
    const gallery = document.createElement('section');
    gallery.className = 'jewelry-gallery';
    gallery.innerHTML = '<h2 class="observance-title">Jewelry for Every Occasion</h2><p class="charity-intro">Explore Hebrew names, meaningful necklaces, bracelets, earrings and fine jewelry. All purchases are made directly with the retailer. Prices and stock can change.</p><p class="holiday-disclosure">These are illustrative category photographs, not photos of the exact products. Select a piece to see its actual photograph, materials and current price. Bitachon Judaica may earn a commission through the existing retailer referral links.</p>' +
      Object.entries(jewelryGroups).map(([name,items]) => '<h3 class="observance-title">' + BJStore.esc(name) + '</h3><div class="holiday-grid">' +
        items.map(({title,url,tile}) => {
          const x=tile%4*100/3, y=Math.floor(tile/4)*100/3;
          const label=BJStore.esc(title), href=BJStore.esc(url);
          return '<article class="holiday-item gift-example-card"><a href="' + href + '" target="_blank" rel="sponsored nofollow external noopener" class="category-sample" aria-label="View actual product: ' + label + '"><span class="category-sample-photo" aria-hidden="true" style="background-image:url(/assets/jewelry-samples.webp);background-size:400% 400%;background-position:' + x + '% ' + y + '%"></span><span class="category-sample-caption">Illustrative sample · actual photos at retailer</span></a><h2>' + label + '</h2><a href="' + href + '" target="_blank" rel="sponsored nofollow external noopener">View actual jewelry &amp; price &rarr;</a><small>ModernTribe · Affiliate link</small></article>';
        }).join('') + '</div>').join('') +
      '<p class="charity-intro"><a class="collection-link" href="/personalized-gifts.html">More personalized gifts &rarr;</a></p><h2 class="observance-title">Original Bitachon Judaica Pieces</h2><p class="charity-intro">Our limited original collection is separate from the retailer listings above.</p>';
    document.getElementById('products').before(gallery);
  }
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
  if (featured && !visible.length) grid.hidden = true;
  grid.innerHTML = visible.map((p,i) => BJStore.card(p,i)).join('') || (featured ? '' :
    '<p class="empty">No pieces to show right now. <a class="collection-link" href="/contact.html">Tell us what you’re looking for</a></p>');
  grid.querySelectorAll('.prod').forEach(card => card.onclick = () => BJStore.open(visible[card.dataset.i]));
  if (pages < 2) return;
  const nav = document.getElementById('pages');
  function add(n, label) {
    const a = document.createElement('a');
    a.className = 'catchip';
    a.href = '/browse.html?group=' + encodeURIComponent(key) + '&page=' + n;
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
