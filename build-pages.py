#!/usr/bin/env python3
# Builds basic on-brand subpages for Bitachon Judaica, sharing one stylesheet.
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Bitachon Judaica</title>
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=Playfair+Display:wght@500;600&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=quick-15">
<link rel="stylesheet" href="/assets/refinement.css?v=20261229-holiday-collections">
<script>/* On the live site read our own API. Anywhere else (Vercel preview, localhost) read the
live API so previews show the real products. */
window.BJ_API=/(^|\\.)bitachonjudaica\\.com$/.test(location.hostname)?"":"https://bitachonjudaica.com";</script>
<script src="/assets/catalog-photos.js"></script>
<script src="/assets/cart.js" defer></script>
<script src="/assets/store-closure.js?v=20261023-notice" defer></script>
<script src="/assets/external-links.js" defer></script>
</head>
<body>\n
<div class="shabbos-notice" data-persistent-notice role="note" aria-label="Shabbos and Yom Tov observance">OUR SHOP IS CLOSED ON SHABBOS AND YOM TOV. PLEASE VISIT US AGAIN AFTERWARD.</div>
<div class="local-zmanim-notice" role="region" aria-label="Local Shabbos and Yom Tov times" style="padding:9px 16px;background:#eef4fb;color:#26303C;font-family:Jost,sans-serif;font-size:clamp(18px,2vw,21px);line-height:1.5;text-align:center;border-bottom:1px solid #B8923D">
  <span>Enter your ZIP code or city at <a href="https://www.myzmanim.com/search.aspx?lang=en" target="_blank" rel="noopener" style="color:#203F69;font-weight:600;text-decoration:underline;text-underline-offset:3px">MyZmanim.com</a> for Shabbos and Yom Tov times.</span>
</div>
<header>
  <div class="topbar">
    <a href="/" class="logo brand"><span class="brand-definition">(<strong>Bitachon:</strong> Trusting that Hashem is orchestrating everything!)</span><img class="logo-img" src="/assets/logo.png" alt="Bitachon Judaica"><span><span class="brand-text">Bitachon Judaica</span><span class="brand-destination">The Complete Jewish Shopping Destination</span><span class="brand-descriptor">“The Jewish Warehouse”</span><span class="brand-promise">Know what you want but can\'t find it? Tell us.</span></span></a>
    <div class="header-links"><nav aria-label="Main navigation"><ul>
      <li><a href="/about.html">About</a></li>
      <li><a href="/shop.html">Shop</a></li>
      <li class="menu-cart"><a class="icons cart-link" href="/cart.html">Cart (<span data-cart-count>0</span>)</a></li>
      <li><a href="/contact.html">Contact</a></li>
    </ul></nav></div>
  </div>
</header>
<main>
"""

FOOT = """</main>
<footer>\n  <div class="wrap shopping-signoff"><p>Enjoy shopping</p><a href="/shop.html">Explore the shop &rarr;</a></div>
  <div class="wrap frow">
    <div class="flogo">BITACHON JUDAICA</div>
    <nav><ul style="display:flex;gap:30px;list-style:none;font-size:12px;letter-spacing:.18em;text-transform:uppercase">
      <li><a href="/about.html">About</a></li>
      <li><a href="/shop.html">Shop</a></li>
      <li><a href="/books.html">Seforim &amp; Jewish Books</a></li>
      <li><a href="/bulk.html">Bulk Orders</a></li>
      <li><a href="/shipping.html">Shipping</a></li>
      <li><a href="/contact.html">Contact</a></li>
    </ul></nav>
  </div>
  <div class="wrap fbtm">Copyright 2026 Bitachon Judaica</div>
</footer>
</body>
</html>
"""

def page(filename, title, body, full_title=None):
    html = HEAD.format(title=title) + body + FOOT
    if filename == "index.html":
        html = html.replace('<span class="brand-text">Bitachon Judaica</span>', '<h1 class="brand-text">Bitachon Judaica</h1>', 1)
    if full_title:
        html = html.replace(f"<title>{title} | Bitachon Judaica</title>", f"<title>{full_title}</title>", 1)
    with open(os.path.join(OUT, filename), "w") as f:
        f.write(html)
    print("wrote", filename)

def hero(ey, h1, sub=""):
    p = f'<p>{sub}</p>' if sub else ''
    return (f'<div class="page-hero"><span class="ey">{ey}</span><h1>{h1}</h1>'
            f'{p}<div class="divider"></div></div>')

def grid(category):
    arg = "null" if category is None else '"' + category.replace('"', '\\"') + '"'
    return ('<section><div class="wrap">'
            '<div id="search" class="searchwrap"></div>'
            '<nav id="catnav" class="catnav"></nav>'
            '<div id="products" class="cats"></div>'
            '</div></section>'
            '<script src="/assets/store.js?v=20261022-compact"></script>'
            f'<script>BJStore.renderSearch("search");BJStore.render("products", {arg});'
            f'BJStore.renderCats("catnav", {arg})</script>')

book_collections = [
    ("Tanach", "Torah, Prophets, and Writings in one volume."),
    ("Chumash", "The Five Books of the Torah for the weekly parashah."),
    ("Tehillim", "Psalms for moments of gratitude, comfort, and prayer."),
    ("Siddurim", "Prayer books for weekdays and Shabbos."),
    ("Machzorim", "Prayers for the High Holidays and festivals."),
    ("Children's Jewish Books", "Torah stories and picture books to read together."),
    ("Jewish Thought &amp; Inspiration", "Books on faith, character, and daily Jewish life."),
    ("Personalized Gift Editions", "Keepsake books for a simcha or special milestone."),
]
book_cards = "".join(
    f'<li><h2>{label}</h2><p>{description}</p></li>'
    for label, description in book_collections
)
books_title = "Seforim &amp; Jewish Books"
page("books.html", books_title,
     hero("Coming soon", books_title, "We’re gathering books for your home, your learning, and the people you love.") +
     f'<div class="wrap"><ul class="book-collections">{book_cards}</ul></div>')

def band(ey, h2, href, label):
    return f'<div class="band"><div class="wrap"><span class="ey">{ey}</span><h2>{h2}</h2><a href="{href}">{label}</a></div></div>'

# ---- Shop (all products + dynamic category nav) ----
# ---- Homepage: a storefront, not a splash page. Everything she sells is visible right away. ----
# Saved for restoration once an approved product photo is available.
# Intentionally omitted from visitor-facing pages at the owner's request.
SURI_AMAZON_RECOMMENDATION = """
    <nav class="gift-buttons" aria-label="Featured Amazon product">
      <a href="https://www.amazon.com/dp/B0FV3MYNJN?&amp;linkCode=ll2&amp;tag=bitachonjudai-20&amp;linkId=aed4c3a89ac3d2c519270dbeb2193af1&amp;language=en_US&amp;gaOptInStatus=true&amp;ref_=as_li_ss_tl" target="_blank" rel="sponsored external noopener"><span>SURI Glass Kiddush Cup Set<small style="display:block;font-size:13px;line-height:1.5;margin-top:6px">Glass Kiddush cup with matching base. View on Amazon.</small></span><span aria-hidden="true">&#8599;</span></a>
    </nav>
    <p class="gift-shopping-note">This featured product is an Amazon affiliate recommendation. Purchase on Amazon; it is not sold or fulfilled by Bitachon Judaica. As an Amazon Associate I earn from qualifying purchases.</p>
"""

# Shopping shortcuts use the existing catalog without changing product records.
shopping_groups = [
    ("books", "Seforim &amp; Jewish Books"),
    ("shabbos", "Shabbos &amp; Yom Tov"),
    ("mezuzahs", "Mezuzahs"),
    ("jewelry", "Jewelry"),
    ("art", "Jewish Art"),
    ("home", "Home Décor"),
    ("clothing", "Clothing &amp; Accessories"),
    ("sheitels", "Sheitels"),
    ("baby", "Baby &amp; Pregnancy"),
    ("children", "Children's Gifts"),
    ("personalized", "Personalized Gifts"),
    ("simchas", "Weddings &amp; Simchas"),
    ("under25", "Gifts Under $25"),
    ("luxury", "Luxury Gifts"),
]
shopping_links = ""
for key, label in shopping_groups:
    href = "/books.html" if key == "books" else f"/browse.html?group={key}"
    shopping_links += f'<a href="{href}" data-group="{key}">{label}</a>'


# Seasonal partner collections use our registered affiliate referral ID.
# Prices and availability are intentionally checked at the retailer rather than cached here.
holiday_collections = [
    {
        "slug": "purim", "title": "Purim", "sub": "Festive gifts, costumes, and activities",
        "collection": "purim",
        "items": [
            ("Rainbow Hamantaschen Pin", "rainbow-hamantaschen-pin", "A colorful little Purim gift."),
            ("Purim Painting Set", "purim-plaster-painting-set-for-kids", "A holiday craft for children."),
            ("Happy Purim Balloons", "happy-purim-balloon-banner", "Festive decoration for the celebration."),
            ("Purim Baby Onesie", "purim-costume-baby-oneise", "A playful outfit for the youngest guests."),
            ("Purim Youth T-Shirt", "purim-costume-youth-short-sleeve-t-shirt", "A fun holiday outfit for children."),
            ("Jewish Holiday Book", "jewish-holiday-book", "An activity book for family learning."),
            ("Reusable Gift Bags", "moderntribe-gift-bags-set-of-four", "Dress up a thoughtful mishloach manot gift."),
            ("Jewish Foods Kitchen Towel", "jewish-foods-kitchen-towel", "A practical gift for a host."),
        ],
    },
    {
        "slug": "passover", "title": "Passover (Pesach)", "sub": "Seder essentials, gifts, and family activities",
        "collection": "passover",
        "items": [
            ("Seder Traditions Melamine Plate", "seder-traditions-melamine-seder-plate", "A practical centerpiece for the Seder table."),
            ("Soft Blue Porcelain Matzah Plate", "handmade-porcelain-matzah-plate", "A serving piece for the matzah."),
            ("Express Haggadah", "express-haggadah-1", "Review the edition and format on the retailer’s page."),
            ("Express Haggadah Set of 10", "express-haggadah-set-of-10", "A multipack for groups; review the edition."),
            ("Acrylic Matzah Box", "acrylic-passover-matzah-box-by-sketch-blue-studio", "An acrylic container for your Seder table."),
            ("10 Plagues Coasters", "10-plagues-passover-coasters-set-of-11", "A conversation starter at the Seder."),
            ("Matzah Blanket", "matzah-blanket", "A cozy, playful Passover-themed gift."),
            ("Matzah Ballers Jersey", "matzah-ballers-unisex-sports-jersey", "A lighthearted holiday outfit."),
            ("Spode Seder Plate", "spode-seder-plate", "A traditional table gift."),
            ("Gold and Blue Glass Seder Plate", "24k-gold-blue-seder-plate-by-israel-museum", "A decorative special-occasion gift."),
            ("Wicked Afikomen Bag", "wicked-afikomen-bag", "A playful accessory for the Seder."),
            ("Value Seder Plates — Case of 24", "melamine_seder_plate", "A multipack for school and community events."),

        ],
    },
    {
        "slug": "sukkos", "title": "Sukkos", "sub": "Sukkah décor, table gifts, and holiday essentials",
        "collection": "sukkot",
        "items": [
            ("Premium Esrog & Lulav Set", "etrog-lulav-set", "Check the retailer for seasonal availability."),
            ("Standard Esrog & Lulav Set", "etrog-lulav-set-from-israel", "Check current availability and shipping."),
            ("Jewish Blessing Hamsa Garland", "jewish-blessing-hamsa-garland", "A decorative garland for the holiday."),
            ("Star of David Tealight Holder", "star-shaped-tealight-candle-holder", "A decorative piece for the table."),
            ("Blue Hamsa Serving Set", "bohemian-blue-hamsa-dipping-and-serving-set", "A shared serving piece for a holiday meal."),
            ("Blue Marble Challah Board", "blue-marble-glass-challah-board", "A table accessory for Yom Tov."),
            ("Floral Challah Cover", "embroidered-floral-and-birds-challah-cover-by-yair-emanuel-gold", "An embroidered table accessory."),
            ("Star of David Serving Platter", "spode-oval-star-of-david-platter", "A serving piece for a festive meal."),
        ],
    },
    {
        "slug": "shabbos", "title": "Shabbos", "sub": "Candles, Kiddush cups, challah boards, and more",
        "collection": "shabbat",
        "items": [
            ("Personalized Wood Challah Board", "tri-color-wood-challah-board-mixed-wood", "Explore engraving and wood options."),
            ("Woman of Valor Candle Holders", "women-of-valor-candleholders-gold", "An elegant gift for the Shabbos table."),
            ("Hammered Shabbos Candlesticks", "medium-silver-nickel-hammered-candlesticks-by-yair-emanuel", "A classic pair of candle holders."),
            ("Hand-Painted Shabbos Candles", "hand-painted-sunset-shabbat-candles-pack-of-4", "A colorful set of candles."),
            ("Glass Kiddush Cup & Candlestick Set", "shabbat-set", "Explore the coordinated glass pieces."),
            ("Embroidered Floral Challah Cover", "embroidered-floral-and-birds-challah-cover-by-yair-emanuel-gold", "An embroidered cover for the table."),
            ("Pink Oak Street Kiddush Cup", "pink-oak-street-kiddush-cup-by-kate-spade-new-york", "A modern Kiddush cup for the Shabbos table."),
            ("Ocean Waves Shabbos Candles", "ocean-waves-shabbat-candles-12-pack-12-pack", "A decorative candle set."),
        ],
    },
]

def moderntribe_link(path):
    return "https://moderntribe.com/" + path + "?aff=324"

def holiday_home_links():
    return '<div class="season-links">' + ''.join(
        f'<a class="season-card" href="/{h["slug"]}.html"><strong>{h["title"]}</strong><span>{h["sub"]}</span><span class="season-action">Explore collection &rarr;</span></a>'
        for h in holiday_collections
    ) + '</div>'

season_section = '<section class="season-section"><div class="wrap"><h2>Shop Shabbos &amp; Yom Tov</h2>' + holiday_home_links() + '</div></section>'

for h in holiday_collections:
    cards = ''.join(f'<article class="holiday-item"><h2>{label}</h2><p>{desc}</p><a href="{moderntribe_link("products/"+slug)}" target="_blank" rel="sponsored nofollow external noopener">See price &amp; availability &rarr;</a><small>Sold by ModernTribe</small></article>' for label, slug, desc in h["items"])
    full_collection = f'<a class="holiday-all" href="{moderntribe_link("collections/"+h["collection"])}" target="_blank" rel="sponsored nofollow external noopener">Browse all {h["title"]} products at ModernTribe &rarr;</a>'
    extra = ''
    if h["slug"] == "shabbos":
        extra = '<div class="holiday-grid"><article class="holiday-item"><h2>KosherLamp® 360</h2><p>Compact Shabbos lamp with color options.</p><a href="https://kosher-innovations.com/kosherlamp360/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">See price &amp; availability &rarr;</a><small>Sold by Kosher Innovations</small></article><article class="holiday-item"><h2>Shabbos Toothbrush</h2><p>See the manufacturer’s product details and options.</p><a href="https://kosher-innovations.com/toothbrush/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">See price &amp; availability &rarr;</a><small>Sold by Kosher Innovations</small></article></div>'
    page(h["slug"]+".html", h["title"], hero("Holiday shopping", h["title"], h["sub"]) + '<section class="wrap holiday-shop"><p class="holiday-disclosure">These are affiliate recommendations. Bitachon Judaica may earn a commission on qualifying purchases. The retailer provides current prices, checkout, shipping and returns. Please confirm availability and suitability with the retailer before ordering.</p>' + full_collection + '<div class="holiday-grid">' + cards + '</div>' + extra + '<a class="holiday-all" href="/shop.html">Continue shopping at Bitachon Judaica &rarr;</a></section>')

home = """
<div class="home-hero">
  <div class="wrap">
    <p style="text-align:center;color:#2B5C99;font-size:20px;line-height:1.5;margin:12px 0">Welcome to Bitachon Judaica!</p>
    <p class="home-kicker">Mezuzah covers, gifts, apparel, sheitels, and Jewish art.</p>
    <h2 class="quick-title">Shop by category</h2>
    <nav class="quick" aria-label="Shop by category">""" + shopping_links + """</nav>
    <div id="search" class="searchwrap"></div>
  </div>
</div>
""" + season_section + """

<section class="gift-discovery" aria-label="Explore gifts on Amazon and Etsy">
  <div class="wrap">
    <nav class="gift-buttons" aria-label="Explore gifts on Amazon">
      <div class="partner-pending"><span>Unique Gifts Under $25</span><span class="pending-label">Coming soon</span></div>
      <div class="partner-pending"><span>Personalized Gifts</span><span class="pending-label">Coming soon</span></div>
      <div class="partner-pending"><span>Jewish Gifts</span><span class="pending-label">Coming soon</span></div>
    </nav>
    <h3 class="gift-retailer-heading">Amazon gifts · Coming soon</h3>



    <nav class="gift-buttons" aria-label="Explore gifts on Etsy">
      <div class="partner-pending"><span>Unique Gifts Under $25</span><span class="pending-label">Coming soon</span></div>
      <div class="partner-pending"><span>Personalized Gifts</span><span class="pending-label">Coming soon</span></div>
      <div class="partner-pending"><span>Jewish Gifts</span><span class="pending-label">Coming soon</span></div>
    </nav>
    <h3 class="gift-retailer-heading">Etsy gifts · Coming soon</h3>
\n    <p class="gift-shopping-note">We are verifying shopping links and partner accounts. Categories marked Coming soon are not yet available through Bitachon Judaica.</p>
    <div class="more-gift-shops">
      <h3>More Jewish Gift Shops</h3>
      <style>
        .moderntribe-discovery{display:grid;grid-template-columns:minmax(0,1fr) 120px;gap:24px;align-items:start}
        .moderntribe-banner{width:120px;max-width:100%;margin:12px auto 24px;text-align:center}
        .moderntribe-banner a,.moderntribe-banner img{display:block;width:100%;height:auto}
        .moderntribe-banner figcaption{font-size:12px;line-height:1.5;margin-top:8px;color:#626b75}
        @media(max-width:720px){.moderntribe-discovery{grid-template-columns:minmax(0,1fr);gap:0}.moderntribe-banner{margin-top:0}}
        .featured-gift{display:grid;grid-template-columns:312px minmax(0,1fr);gap:28px;align-items:center;background:#fff;border:1px solid #dce1e7;border-radius:10px;padding:24px;max-width:1040px;margin:24px auto;text-align:left}
        .featured-gift-media{display:flex;justify-content:center;gap:12px;min-width:0}
        .featured-gift-media figure{margin:0;min-width:0}
        .featured-gift-media figcaption{font-size:13px;line-height:1.5;text-align:center;color:#626b75;margin-top:6px}
        .featured-gift img{display:block;width:150px;max-width:100%;height:auto;object-fit:contain}
        .featured-gift .featured-gift-label{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#2B5C99;margin:0 0 8px}
        .featured-gift h4{font-family:"Playfair Display",Georgia,serif;font-size:25px;line-height:1.3;font-weight:500;color:#2B5C99;margin:0 0 10px}
        .featured-gift .featured-gift-description{font-size:16px;line-height:1.6;margin:0 0 16px;color:#26303C}
        .featured-gift-link{display:inline-flex;align-items:center;gap:12px;border:1px solid #2B5C99;border-radius:8px;padding:12px 18px;background:#2B5C99;color:#fff;font-size:16px;line-height:1.4}
        .featured-gift-link:hover{background:#244d80}
        .featured-gift .featured-gift-note{font-size:12px;line-height:1.5;color:#626b75;margin:10px 0 0}
        @media(max-width:820px){.featured-gift{grid-template-columns:minmax(0,1fr);gap:18px;padding:20px;max-width:440px}.featured-gift img{margin:auto}.featured-gift h4{font-size:23px}}
      </style>
      <article class="featured-gift" aria-labelledby="featured-lamp-title">
        <div class="featured-gift-media">
          <figure>
            <a class="featured-gift-artwork" href="https://kosher-innovations.com/kosherlamp360/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener" aria-label="View KosherLamp 360 colors at Kosher Innovations (affiliate link)">
              <img src="https://kosher-innovations.com/wp-content/uploads/2024/01/360_pink-150x150.jpg" width="150" height="150" alt="KosherLamp 360 in pink" loading="lazy" decoding="async">
            </a>
            <figcaption>Pink</figcaption>
          </figure>
          <figure>
            <a class="featured-gift-artwork" href="https://kosher-innovations.com/kosherlamp360/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener" aria-label="Explore KosherLamp 360 at Kosher Innovations (affiliate link)">
              <img src="https://kosher-innovations.com/wp-content/uploads/2024/01/360_SkyBlue-150x150.jpg" width="150" height="150" alt="KosherLamp 360 in sky blue" loading="lazy" decoding="async">
            </a>
            <figcaption>Sky blue</figcaption>
          </figure>
        </div>
        <div>
          <p class="featured-gift-label">A gift for home and travel</p>
          <h4 id="featured-lamp-title">KosherLamp&reg; 360 brand Shabbos Lamp</h4>
          <p class="featured-gift-description">A compact Shabbos lamp for a bedside table or trips away. Explore colors, product details, and rabbinical approvals on the manufacturer's page.</p>
          <a class="featured-gift-link" href="https://kosher-innovations.com/kosherlamp360/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">View lamp and colors <span aria-hidden="true">&#8599;</span></a>
          <p class="featured-gift-note">See current price and availability at Kosher Innovations. Affiliate link. We may earn a commission on qualifying purchases.</p>
        </div>
      </article>
      <article class="featured-gift" aria-labelledby="featured-toothbrush-title">
        <div class="featured-gift-media">
        <a class="featured-gift-artwork" href="https://kosher-innovations.com/toothbrush/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener" aria-label="View Shabbos toothbrushes at Kosher Innovations (affiliate link)">
          <img src="https://kosher-innovations.com/wp-content/uploads/2023/06/Toothbrush_2-150x150.png" width="150" height="150" alt="Kosher Innovations Shabbos toothbrushes" loading="lazy" decoding="async">
        </a>
        </div>
        <div>
          <p class="featured-gift-label">A practical Shabbos essential</p>
          <h4 id="featured-toothbrush-title">Shabbos Toothbrush</h4>
          <p class="featured-gift-description">A separate toothbrush designed for Shabbos. Explore single and 4-pack options, use instructions, and rabbinical approvals on the manufacturer's page. Contains latex.</p>
          <a class="featured-gift-link" href="https://kosher-innovations.com/toothbrush/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">View Shabbos toothbrushes <span aria-hidden="true">&#8599;</span></a>
          <p class="featured-gift-note">See current price and availability at Kosher Innovations. Affiliate link. We may earn a commission on qualifying purchases.</p>
        </div>
      </article>
      <div class="moderntribe-discovery">
      <nav class="gift-buttons" aria-label="More Jewish gift shops">
        <div class="partner-pending"><span>Judaica WebStore</span><span class="pending-label">Coming soon</span></div>

        <div class="partner-pending"><span>Israel Center of Judaica</span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span><span>Judaica.city<small style="display:block;font-size:12px;line-height:1.5;margin-top:4px">Custom kippahs, challah covers, and Kiddush essentials</small></span></span><span class="pending-label">Coming soon</span></div>

        <div class="partner-pending"><span>Israel-Catalog</span><span class="pending-label">Coming soon</span></div>

        <div class="partner-pending"><span><span>Judaica.com<small style="display:block;font-size:12px;line-height:1.5;margin-top:4px">Jewish gifts, Shabbat essentials, and home decor</small></span></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span><span>Kosher Innovations<small style="display:block;font-size:12px;line-height:1.5;margin-top:4px">Practical Shabbos products for the Jewish home</small></span></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span><span>Judaica Mall<small style="display:block;font-size:12px;line-height:1.5;margin-top:4px">Judaica and Jewish gifts for celebrations and the home</small></span></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span><span>ahuva<small style="display:block;font-size:12px;line-height:1.5;margin-top:4px">Judaica, Jewish gifts, holiday treasures, and home decor</small></span></span><span class="pending-label">Coming soon</span></div>
      </nav>
      <figure class="moderntribe-banner">
        <a href="https://moderntribe.com?aff=324" target="_blank" rel="sponsored nofollow external noopener" aria-label="Shop Jewish gifts at ModernTribe (affiliate link)">
          <img src="https://static.affiliatly.com/affiliate_files/banners/11185/160-x-600.png" width="160" height="600" alt="ModernTribe: Cool Jewish Gifts. Colorful Judaica and holiday gifts. Shop Now." loading="lazy" decoding="async">
        </a>
        <figcaption>Affiliate link. We may earn a commission on qualifying purchases.</figcaption>
      </figure>
      </div>
      <h3>Luxury Gifts</h3>
      <nav class="gift-buttons luxury-gift-buttons" aria-label="Explore luxury gifts and jewelry">
        <div class="partner-pending"><span>Silver Menorahs <small>Judaica WebStore</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Silver Candelabras <small>Israel Center of Judaica</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Brilliant Earth <small>Beverly Hills luxury jewelry</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Ashley Zhang Jewelry <small>Manhattan Diamond District fine jewelry</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Amcor Design <small>Diamond District engagement rings and wedding bands</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>The M Jewelers <small>New York personalized gold and silver jewelry</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Jennifer Fisher <small>Beverly Hills fine jewelry</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Goldpoint Jewelry <small>Greenpoint, Brooklyn fine jewelry</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Azra Mehdi Jewelry <small>Beverly Hills fine jewelry</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>FYB Jewelry <small>Brooklyn gold-plated demi-fine jewelry</small></span><span class="pending-label">Coming soon</span></div>

        <div class="partner-pending"><span>Perry Gargano / 242 Grand Jewelry <small>Distinctive jewelry from Williamsburg, Brooklyn</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Jewelry Judaica <small>Jewish necklaces, pendants, and meaningful jewelry</small></span><span class="pending-label">Coming soon</span></div>
        <div class="partner-pending"><span>Judaica WebStore Jewelry <small>Jewish jewelry and gifts for special occasions</small></span><span class="pending-label">Coming soon</span></div>
      </nav>
      <p class="gift-shopping-note">Active shopping links open in a new tab, where you purchase directly from the retailer. Prices and availability may change. Bitachon Judaica may earn a commission on qualifying purchases through ModernTribe and Kosher Innovations affiliate links. Coming soon means the partnership or shopping link is not yet ready.</p>
    </div>

  </div>
</section>
<section class="catalog-section" id="collection">
  <div class="wrap">
    <p class="collection-eyebrow">Discover gifts from Bitachon Judaica</p>
    <div class="catalog-heading"><h2 class="sec-title collection-welcome" id="collection-heading">Enjoy shopping</h2><a class="collection-link" href="/shop.html">View our entire collection &rarr;</a></div>
    <p class="collection-intro collection-help">Know what you want but can\'t find it? <a href="/contact.html">Tell us.</a></p>
    <nav id="catnav" class="catnav"></nav>
    <div id="products" class="cats"></div>
  </div>
</section>
<script src="/assets/store.js?v=20261022-compact"></script>
<script>
window.BJ_HOME = true;
BJStore.renderSearch("search");
BJStore.renderCats("catnav", null);
BJStore.render("products", null, true);
</script>
"""
page("index.html", "Home", home, full_title="Bitachon Judaica")

# The old "made one piece at a time" line is gone on purpose: it is not true of the shirts,
# sheitels, baby gifts, or anything ordered in, only of the clay work.
page("browse.html", "Browse gifts", f"""
<section class="wrap browse">
  <a class="collection-link" href="/shop.html">All categories</a>
  <h1 id="browse-title">Browse gifts</h1>
  <template id="group-labels">{shopping_links}</template>
  <div id="products" class="cats" aria-live="polite">Finding pieces...</div>
  <nav class="catnav" id="pages" aria-label="Result pages"></nav>
</section>
<script src="/assets/store.js?v=20261022-compact"></script>
<script src="/assets/browse.js"></script>
""")
directory = f"""
<div class="wrap browse">
  <h1>Shop by category</h1>
  <nav class="shopping-groups" aria-label="Shop by category">{shopping_links}</nav>
  <h2 class="catalog-group-title">Explore the full collection</h2>
</div>
"""
shop = (season_section + directory + grid(None)
        + band("For schools &amp; groups", "Bulk &amp; custom orders", "/bulk.html", "Request a quote"))
page("shop.html", "Shop", shop)

# mezuzahs.html and apparel.html are intentionally gone. They hardcoded old category names
# ("Mezuzahs", "Apparel & Gifts") that no longer exist since the categories were renamed in the
# admin, so both pages rendered empty. category.html handles every category from the config.

# ---- Generic category page (reads ?c=<category>) ----
category = ('<div class="page-hero"><span class="ey">Collection</span>'
            '<h1 id="cat-title"></h1>'
            '<script>(function(){var c=new URLSearchParams(location.search).get("c");'
            'if(c){document.getElementById("cat-title").textContent=c;'
            'document.title=c+" | Bitachon Judaica";}})();</script>'
            '<div class="divider"></div></div>'
            '<section><div class="wrap">'
            '<div id="search" class="searchwrap"></div>'
            '<nav id="catnav" class="catnav"></nav>'
            '<div id="products" class="cats"></div>'
            '</div></section>'
            '<script src="/assets/store.js?v=20261022-compact"></script>'
            '<script>BJStore.renderSearch("search");'
            'BJStore.renderFromQuery("products","cat-title");'
            'BJStore.renderCats("catnav", new URLSearchParams(location.search).get("c"))</script>')
page("category.html", "Shop", category)

# ---- About (headline + paragraphs come from editable config) ----
about = """
<div class="page-hero" style="padding-top:26px"><span class="ey">Our Story</span><h1 id="about-quote">It began on my mirror</h1><div class="divider"></div></div>
<div class="prose">
  <div id="about-body">
    <p>Every morning I would wake up and write a few words where I would see them first thing: don't worry, Hashem knows what to do. Those little reminders carried me through hard mornings, and slowly they became something I wanted to share.</p>
    <p>Bitachon means knowing that Hashem is always there. That He created us, watches our every step, and knows everything before it happens. When you have bitachon, you don't have to worry, because even the hard is good. It is a lesson Hashem wants us to learn, and He is holding our hand through all of it.</p>
    <p>I shape every piece myself, from a lump of clay to a finished blessing for your home. No two are ever quite the same. My hope is simple: that each piece helps you remember Hashem and feel that He is with you.</p>
  </div>
  <p class="center" style="color:#2B5C99;font-family:'Playfair Display',serif;font-size:22px;margin-top:36px">Trust in Hashem.</p>

</div>

<script>fetch((window.BJ_API||"")+"/api/config").then(function(r){return r.json()}).then(function(c){
  var a=c.about||{}, ct=c.contact||{};
  /* A headline that is really a list of web addresses is the old bug, so ignore it and keep the real one. */
  if(a.quote && a.quote.indexOf("www.")===-1) document.getElementById("about-quote").textContent=a.quote;
  var ps=a.paragraphs||[];
  if(ps.length){document.getElementById("about-body").innerHTML=ps.map(function(p){return "<p>"+p.replace(/&/g,"&amp;").replace(/</g,"&lt;")+"</p>"}).join("")}
}).catch(function(){});</script>
"""
page("about.html", "Our Story", about)

# ---- Bulk ----
bulk = hero("Schools, Shuls &amp; Organizations", "Bulk &amp; Custom Orders",
            "Custom tees and gifts for your group, in any quantity.") + """
<div class="prose">
  <p>Outfitting a school, shul, camp, or organization? We produce custom apparel and gifts in any size run, with personal guidance from the first idea to the final box. Tell us what you are celebrating and we will make it simple.</p>
</div>
<div class="btn-row"><a class="btn" href="/contact.html">Request a Quote</a></div>
"""
page("bulk.html", "Bulk & Custom Orders", bulk)

# ---- Shipping ----
ship = hero("Help", "Shipping &amp; Returns") + """
<div class="prose">
  <h2>Shipping</h2>
  <p>We ship worldwide. Because every piece is handmade, please allow time for your order to be prepared with care before it ships. You will receive tracking once it is on its way.</p>
  <h2>Handmade, one of a kind</h2>
  <p>Small variations are part of the beauty of handcrafted work and are not defects. Each piece is unique.</p>
  <h2>Returns</h2>
  <p>If something arrives damaged, reach out within seven days and we will make it right.</p>
</div>
<div class="btn-row"><a class="btn" href="/contact.html">Questions? Contact us</a></div>
"""
page("shipping.html", "Shipping & Returns", ship)

# ---- Contact (intro/phone come from editable config) ----
contact = """
<div class="page-hero"><span class="ey">Get in Touch</span><h1>Contact</h1><p id="c-intro">We would love to hear from you.</p><div class="divider"></div></div>
<div id="c-block" class="center" style="max-width:560px;margin:0 auto 6px;color:#3a4452"></div>
<script>fetch((window.BJ_API||"")+"/api/config").then(function(r){return r.json()}).then(function(c){var ct=c.contact||{};if(ct.intro)document.getElementById("c-intro").textContent=ct.intro;var b="";if(ct.phone)b+='<p style="font-family:\\'Playfair Display\\',serif;font-size:20px"><a style="color:#2B5C99" href="'+(ct.phoneHref||("tel:"+ct.phone))+'">'+ct.phone+"</a></p>";if(ct.subtext)b+="<p>"+ct.subtext+"</p>";document.getElementById("c-block").innerHTML=b;}).catch(function(){});</script>
""" + """
<form class="form" id="cform">
  <label>Name</label><input type="text" id="cf_name" placeholder="Your name" required>
  <label>Email</label><input type="email" id="cf_email" placeholder="you@email.com" required>
  <label>Message</label><textarea id="cf_msg" placeholder="Tell us what you are looking for" required></textarea>
  <div class="center"><button type="submit">Send Message</button></div>
  <p class="alt">This opens your email app with the message ready to send, or write to
    <a style="color:#2B5C99" href="mailto:bitachonjudaica@gmail.com">bitachonjudaica@gmail.com</a>.</p>
</form>
<script>
/* ponytail: hands the message to the visitor's own email app. No mail server to run or pay for.
   Swap for a real form service if visitors without a mail app start dropping off. */
document.getElementById("cform").addEventListener("submit", function(e){
  e.preventDefault();
  var n=document.getElementById("cf_name").value.trim(),
      m=document.getElementById("cf_msg").value.trim(),
      r=document.getElementById("cf_email").value.trim();
  var body=m+"\\n\\n"+n+(r?"\\n"+r:"");
  location.href="mailto:bitachonjudaica@gmail.com?subject="+encodeURIComponent("Website message from "+n)+"&body="+encodeURIComponent(body);
});
</script>
"""
page("contact.html", "Contact", contact)

print("done")


page("cart.html", "Your cart", """
<div class="wrap cart-page">
  <p class="ey">A little something meaningful</p>
  <h1>Your shopping cart</h1>
  <p class="cart-intro">Gather your favorites, then call us to place your order.</p>
  <div id="cart-content" aria-live="polite"></div>
  <noscript>Please enable JavaScript to use your cart, or call (224) 645-2752 to order.</noscript>
</div>
""")






















