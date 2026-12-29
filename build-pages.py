#!/usr/bin/env python3
# Builds basic on-brand subpages for Bitachon Judaica, sharing one stylesheet.
import os, json, html, re
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")

# Shared, readable page navigation. Keep photographic sections and category tiles unchanged.
NAV_GROUPS = [
    ("Gifts &amp; Judaica", [
        ("Jewish Gift Catalog", "/gifts.html"),
        ("Unique Gifts for the Person Who Has Everything", "/unique-gifts.html"),
        ("Seforim &amp; Jewish Books", "/books.html"),
        ("Tallis &amp; Tefillin", "/tallis-tefillin.html"),
        ("Shabbos &amp; Yom Tov", "/shabbos.html"),
        ("Jewish Holidays &amp; Observances", "/holidays.html"),
        ("Handmade Jewish Items &amp; Mezuzahs", "/handmade.html"),
        ("Jewelry", "/browse.html?group=jewelry"),
        ("Jewish Art", "/browse.html?group=art"),
        ("Home Décor", "/browse.html?group=home"),
        ("Clothing &amp; Accessories", "/browse.html?group=clothing"),
        ("Sheitels &amp; Wigs", "/sheitels.html"),
        ("Maternity, Nursing &amp; Baby", "/maternity-baby.html"),
        ("Children's Gifts", "/browse.html?group=children"),
        ("Personalized Gifts &amp; Custom Keepsakes", "/personalized-gifts.html"),
        ("Weddings &amp; Simchas", "/browse.html?group=simchas"),
        ("Gifts Under $25", "/browse.html?group=under25"),
        ("Luxury Gifts", "/browse.html?group=luxury"),
    ]),
    ("Discover Your Jewishness", [
        ("Jewish Learning &amp; Education", "/jewish-learning.html"),
        ("Jewish Schools &amp; Teachers", "/jewish-schools.html"),
        ("Buy Jewish Flash Cards", "/shop-flash-cards.html"),
        ("Jewish Music", "/jewish-music.html"),
        ("Keeping Kosher &amp; Kosher Food", "/keeping-kosher.html"),
        ("Shabbos Appliances &amp; Kosher Kitchen", "/shabbos-appliances.html"),
        ("Begin Keeping Kosher", "/begin-keeping-kosher.html"),
        ("Begin Keeping Shabbos", "/begin-keeping-shabbos.html"),
        ("Tefillah, Torah &amp; Shiurim", "/tefillah-torah.html"),
        ("Listen &amp; Learn Hebrew &amp; Prayers", "/jewish-listening.html"),
        ("Free Jewish Flash Cards", "/jewish-flash-cards.html"),
    ]),
    ("Giving &amp; Group Orders", [
        ("Tzedakah &amp; Maaser", "/tzedakah.html"),
        ("Donate to Your Favorite Shul", "/shul-directory.html"),
        ("Donate to Jewish Schools", "/jewish-schools.html#school-giving"),
        ("Bulk &amp; Custom Orders", "/bulk.html"),
    ]),
]
def category_sidebar(filename):
    actual = "/" if filename == "index.html" else "/" + filename
    def nav_link(label, url):
        current = ' aria-current="page"' if actual == url else ''
        return f'<a href="{url}"{current}>{label}</a>'
    groups = ''.join(f'<details class="section-nav-group" name="section-nav-group"><summary><span>{label}</span><span class="section-group-indicator" aria-hidden="true"></span></summary><div class="section-nav-links">' + ''.join(nav_link(name,url) for name,url in items) + '</div></details>' for label,items in NAV_GROUPS)
    return '<aside class="section-navigation" aria-label="Explore Bitachon Judaica"><details class="section-nav-details" id="section-nav-details" open><summary><span>Browse Categories</span><span class="section-nav-indicator" aria-hidden="true"></span></summary><nav aria-label="All shopping and Jewish life categories"><div class="section-nav-primary">' + nav_link("Buy Gifts","/gifts.html") + nav_link("All Categories","/shop.html") + nav_link("Sheitels &amp; Wigs","/sheitels.html") + nav_link("Discover Your Jewishness","/#discover-jewishness") + '</div><form class="section-nav-search" action="/gifts.html" method="get" role="search" aria-label="Search gift catalog"><label for="quick-gift-search">Find a gift</label><div><input id="quick-gift-search" type="search" name="q" placeholder="e.g. Kiddush cup" required maxlength="100"><button type="submit">Find</button></div></form><p class="section-nav-hint">Choose a section to see more.</p><div class="section-nav-groups">' + groups + '</div></nav></details></aside>'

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
<link rel="stylesheet" href="/assets/refinement.css?v=20261229-expanded-gift-catalog">
<link rel="stylesheet" href="/assets/category-navigation.css?v=3">
<script src="/assets/category-navigation.js?v=2" defer></script>
<script>/* On the live site read our own API. Anywhere else (Vercel preview, localhost) read the
live API so previews show the real products. */
window.BJ_API=/(^|\\.)bitachonjudaica\\.com$/.test(location.hostname)?"":"https://bitachonjudaica.com";</script>
<script src="/assets/catalog-photos.js"></script>
<script src="/assets/cart.js" defer></script>
<script src="/assets/store-closure.js?v=20261023-notice" defer></script>
<script src="/assets/external-links.js?v=20261229-shmiras-einayim" defer></script>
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
      <li><a href="/">Home</a></li>
      <li><a href="/shop.html" class="main-categories-link">All Categories</a></li>
      <li><a href="/gifts.html" class="main-buy-link">Buy Gifts</a></li>
      <li><a href="/about.html">About</a></li>
      <li class="menu-cart"><a class="icons cart-link" href="/cart.html">Cart (<span data-cart-count>0</span>)</a></li>
      <li><a href="/contact.html">Contact</a></li>
    </ul></nav></div>
  </div>
</header>
<div class="site-content-shell">
{sidebar}
<main id="main-content">
"""

FOOT = """</main>
</div>
<footer>\n  <div class="wrap shopping-signoff"><p>Enjoy shopping</p><a href="/shop.html">Browse all categories &rarr;</a></div>
  <div class="wrap frow">
    <div class="flogo">BITACHON JUDAICA</div>
    <nav><ul style="display:flex;gap:30px;list-style:none;font-size:12px;letter-spacing:.18em;text-transform:uppercase">
      <li><a href="/about.html">About</a></li>
      <li><a href="/shop.html">All Categories</a></li>
      <li><a href="/gifts.html">Buy Gifts</a></li>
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
    html = HEAD.format(title=title, sidebar=category_sidebar(filename)) + body + FOOT
    if filename in ("index.html", "gifts.html"):
        html = html.replace("</head>", '<link rel="stylesheet" href="/assets/gift-example-cards.css?v=1">\n</head>', 1)
    if filename in ("index.html", "shop.html"):
        html = html.replace("</head>", '<link rel="stylesheet" href="/assets/category-pictures.css?v=10">\n</head>', 1)
    if filename in ("index.html", "jewish-listening.html", "jewish-flash-cards.html"):
        html = html.replace("</head>", '<link rel="stylesheet" href="/assets/jewish-learning-tools.css?v=1">\n</head>', 1)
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
            '<script src="/assets/store.js?v=20261229-handmade"></script>'
            f'<script>BJStore.renderSearch("search");BJStore.render("products", {arg});'
            f'BJStore.renderCats("catnav", {arg})</script>')

books_title = "Seforim &amp; Jewish Books"
book_options = [
    ("Jewish Books", "collections/jewish-books"),
    ("Haggadahs &amp; Passover Books", "collections/haggadahs"),
    ("Jewish Holiday Book", "products/jewish-holiday-book"),
    ("My Family Haggadah", "products/my-family-haggadah-board-book"),
    ("Shabbos Shalom Board Book", "products/shabbat-shalom-lets-rest-and-reset-board-book"),
    ("Express Haggadah Set of Ten", "products/express-haggadah-set-of-10"),
]
book_cards = ''.join(f'<a href="https://moderntribe.com/{path}?aff=324" target="_blank" rel="sponsored nofollow external noopener">{name}</a>' for name,path in book_options)
page("books.html", books_title, hero("Jewish learning", books_title, "Explore books for Jewish life, children and Yom Tov.") +
    '<section class="gift-discovery"><div class="wrap"><p class="holiday-disclosure">These books are affiliate recommendations. Check the retailer for edition, current price, and availability. Bitachon Judaica may earn a commission on qualifying purchases.</p><nav class="gift-buttons" aria-label="Jewish books">'+book_cards+'</nav><p><a class="collection-link" href="/contact.html">Looking for a particular sefer? Tell us.</a></p></div></section>')

# New curated departments: affiliate products and clearly labeled direct retailer links.
def shop_dept_cards(items, action="View selection &amp; current price"):
    return '<div class="holiday-grid">' + ''.join(
        f'<article class="holiday-item"><h2>{title}</h2><p>{desc}</p><a href="{url}" target="_blank" rel="{"sponsored nofollow external noopener" if aff else "external noopener"}">{action} &rarr;</a><small>{seller} · {"Affiliate link" if aff else "Direct retailer link (no commission)"}</small></article>'
        for title, desc, url, seller, aff in items
    ) + '</div>'
def mt_card(title, desc, path):
    return (title, desc, 'https://moderntribe.com/' + path + '?aff=324', 'ModernTribe', True)
def direct_card(title,desc,url,seller):
    return (title,desc,url,seller,False)
def dept_section(title,items):
    return f'<h2 class="observance-title">{title}</h2>' + shop_dept_cards(items)
dept_disclosure = '<p class="holiday-disclosure">Shop directly with the listed retailer for current prices, product details and delivery. Bitachon Judaica may earn a commission on qualifying purchases through links labeled affiliate. Direct retailer links are provided for convenience and do not earn us commission.</p>'
dept_end = '<p><a class="holiday-all" href="/shop.html">Return to all categories &rarr;</a></p>'

tallis_items = [
    mt_card("Blue Woven Striped Tallit", "An affordable starting option for this collection; cotton blend with matching bag and kippah.", "products/blue-embroidered-tallit-with-atara-and-woven-stripes"),
    mt_card("Black and Silver Shvotim Tallis", "Traditional striped design by Zion Tallis; choose the appropriate size.", "products/black-and-silver-stripe-shvotim-talis"),
    mt_card("Blue and Silver Shvotim Tallis", "Explore the two sizes of this woven tallis by Zion Tallis.", "products/blue-and-silver-stripe-shvotim-talis"),
    mt_card("Choshen Tallit", "A premium artisan design by Goren Judaica.", "products/choshen-tallit"),
    mt_card("Watercolor Pomegranate Tallit", "Fine artisan tallis with decorative beading for a special occasion.", "products/watercolor-pomegranate-with-seafoam-beading-tallit"),
    mt_card("Browse All Tallis Options", "Compare styles, materials and prices across the full collection.", "collections/tallis"),
]
tefillin_items = [
    direct_card("Basic Ashkenazi Tefillin", "An entry-level set from a specialist retailer. Confirm the writing style, handedness and certification.", "https://mezuzahstore.com/products/basic-kosher-tefillin", "Mezuzah Store"),
    direct_card("Mehudar Gassot Ashkenazi Tefillin", "A premium set; review the retailer’s exact details and supervision.", "https://mezuzahstore.com/products/mehudar-tefillin", "Mezuzah Store"),
    direct_card("Compare Tefillin Sets", "Browse Ashkenazi, Sephardi and Chabad options, including Gassot, bar mitzvah sets and accessories.", "https://mezuzahstore.com/collections/tefillin", "Mezuzah Store"),
]
page("tallis-tefillin.html","Tallis &amp; Tefillin",hero("Prayer essentials","Tallis &amp; Tefillin","Explore everyday and premium choices, from first purchases to meaningful gifts.") + '<section class="wrap holiday-shop">'+dept_disclosure+'<p class="holiday-disclosure">Ask your Rav or a trusted sofer which tallis and tefillin meet your minhag and halachic requirements. Confirm Kashrus and the actual product specifications before purchase.</p>'+dept_section("Tallis",tallis_items)+dept_section("Tefillin",tefillin_items)+dept_end+'</section>')

music_items = [
    direct_card("Buy Jewish Albums &amp; Downloads", "Shop Jewish music for children and adults, including albums, CDs, USBs and licensed downloads.", "https://mostlyshop.com/pages/music", "Mostly Music"),
    direct_card("Yiddish Music", "Shop Yiddish albums and USB collections.", "https://mostlyshop.com/collections/yiddish-music", "Mostly Music"),
    direct_card("Cantorial Music", "Browse chazzanus and cantorial recordings available for purchase.", "https://mostlyshop.com/collections/cantorial", "Mostly Music"),
    direct_card("Music Players &amp; Electronics", "Compare listening devices and music accessories for the home and travel.", "https://mostlyshop.com/collections/all-electronics", "Mostly Music"),
    direct_card("24Six Music &amp; Family Audio", "Jewish music, stories, and podcasts through the official streaming service.", "https://24six.app/", "24Six"),
    direct_card("24Six Solo SELECT", "Explore a dedicated player and the available subscription options.", "https://shop.24six.app/products/24six-solo-select", "24Six"),
    direct_card("Naki Screen-Free Audio", "Jewish music, children's stories, Torah shiurim and screen-free listening devices.", "https://naki.audio/", "Naki"),
    direct_card("Spotify", "General streaming service, not exclusively Jewish. Search for your favorite Jewish artists and albums; subscriptions do not purchase individual recordings.", "https://www.spotify.com/us/premium/", "Spotify"),
]
# Legal sheet music and instruction destinations only; no scores, lyrics, or recordings hosted.
big_note_piano = [
    direct_card("Tradition — Jewish Music (Very Easy / Big Note Piano)", "Robert Schultz’s large-note arrangement collection for holidays, weddings and familiar Jewish favorites.", "https://schultzmusic.com/product/tradition-jewish-music-2/", "Schultz Music Publications"),
    direct_card("Enjoy Big Note Jewish Holiday Songs", "A big-note holiday piano folio with easy hands-together arrangements; confirm current stock.", "https://www.stantons.com/sheet-music/title/enjoy-big-note-jewish-holiday-songs/AF9544/", "Stanton's Sheet Music"),
    direct_card("Jewish Favorites — Teaching Little Fingers to Play", "Mid-elementary piano repertoire with optional teacher accompaniment.", "https://www.halleonard.com/product/416532/jewish-favorites", "Hal Leonard"),
    direct_card("Chanukah &amp; Other Hebrew Holiday Songs", "Easy arrangements of Hebrew and Yiddish favorites with lyrics and guitar chords.", "https://www.alfred.com/products/chanukah-other-hebrew-holiday-songs-00-6696", "Alfred Music"),
    direct_card("18 Chanukah Songs for the Young Pianist", "Gentle easy-piano arrangements from different Jewish traditions.", "https://www.halleonard.com/product/191002/18-chanukah-songs-for-the-young-pianist", "Hal Leonard"),
    direct_card("The Best Songs Ever — Big Note Piano", "General popular and classical favorites in a large-note edition; not exclusively Jewish.", "https://www.halleonard.com/product/310425/the-best-songs-ever-6th-edition", "Hal Leonard"),
]
beginning_piano_methods = [
    direct_card("Alfred’s Basic Adult All-in-One Course, Book 1", "General beginner method for adults, including lesson, theory and technique in a spiral-bound edition.", "https://www.alfred.com/products/alfred-s-basic-adult-all-in-one-course-book-1-00-5753", "Alfred Music"),
    direct_card("Play Piano Now! Adult Piano Course, Book 1", "General piano method for busy adults; gradual introduction with extra sight-reading practice.", "https://www.alfred.com/products/alfred-s-basic-adult-piano-course-play-piano-now-book-1-00-17193", "Alfred Music"),
    direct_card("Adult Piano Adventures, Level 1", "General Faber method for adult beginners or returning learners; select the all-in-one course.", "https://pianoadventures.com/piano-books/adult-piano-adventures/level-1/", "Faber Piano Adventures"),
]
beginning_guitar_methods = [
    direct_card("Jewish Guitar Lessons", "Explore beginning guitar, chords and accompaniment instruction from a Jewish music teaching provider.", "https://playjewishmusic.com/lessons/", "Play Jewish Music"),
    direct_card("Alfred’s Basic Guitar Method, Book 1", "General beginner guitar instruction, tuning, reading, chords and basic technique.", "https://www.alfred.com/products/alfred-s-basic-guitar-method-1-third-edition-00-33304", "Alfred Music"),
    direct_card("Beginning Guitar for Adults", "General step-by-step guitar method using readable notation, tablature and chord diagrams.", "https://www.alfred.com/products/beginning-guitar-for-adults-00-40136", "Alfred Music"),
]
other_instruments = [
    direct_card("Beginning Violin — Sound Innovations Book 1", "General first-year method for young and adult learners with a teacher.", "https://www.alfred.com/products/sound-innovations-for-string-orchestra-book-1-00-34593", "Alfred Music"),
    direct_card("Beginning Flute — Sound Innovations Book 1", "General beginner method for flute students.", "https://www.alfred.com/products/sound-innovations-for-concert-band-book-1-00-34527", "Alfred Music"),
    direct_card("Beginning Clarinet, Saxophone, Brass &amp; Percussion", "General first-year method series with books for specific instruments.", "https://www.alfred.com/collections/sound-innovations-for-concert-band-book-1", "Alfred Music"),
    direct_card("Beginning Ukulele — Basic Ukulele Method 1", "General first steps in tuning, chords, notation and strumming.", "https://www.alfred.com/products/alfred-s-basic-ukulele-method-1-00-46014", "Alfred Music"),
    direct_card("All Time Klezmers — Violin", "Published Jewish instrumental repertoire for learners with basic violin skills.", "https://www.halleonard.com/product/44005558/all-time-klezmersall-time-klezmers", "Hal Leonard"),
    direct_card("All Time Klezmers — Clarinet", "Published Jewish instrumental repertoire for learners with basic clarinet skills.", "https://www.halleonard.com/product/44006350/all-time-klezmers", "Hal Leonard"),
    direct_card("All Time Klezmers — Flute", "Published Jewish instrumental repertoire in a flute edition.", "https://www.halleonard.com/product/44006351/all-time-klezmers", "Hal Leonard"),
    direct_card("Jewish Songs for Accordion", "Arranged Jewish favorites for accordion players with basic skills.", "https://www.halleonard.com/product/312105/", "Hal Leonard"),
    direct_card("Jewish Song Hits for Ukulele", "A Jewish repertoire collection for ukulele players; check international delivery or digital options with the seller.", "https://www.stretta-music.uk/jewish-song-hits-for-ukulele-nr-1204214.html", "Stretta Music"),
]

holiday_piano_books = [
    direct_card("Easy Piano Jewish Holiday Song Classics", "Robert Schultz’s easy-piano collection for Shabbos and the Jewish holidays.", "https://www.alfred.com/products/easy-piano-jewish-holiday-song-classics-00-f3319p2x", "Alfred Music"),
    direct_card("Top-Requested Jewish Holiday Songs", "Piano, vocal and guitar arrangements for family learning and holiday preparation.", "https://www.alfred.com/products/top-requested-jewish-holiday-songs-sheet-music-00-42662", "Alfred Music"),
    direct_card("Jewish Songs for Children", "Sharon Kaplan’s piano book for learning songs of the Jewish year.", "https://www.alfred.com/products/jewish-songs-for-children-00-el9746", "Alfred Music"),
    direct_card("Famous &amp; Fun Jewish Songs, Book 1", "Beginner-friendly piano arrangements including holiday favorites.", "https://www.alfred.com/products/famous-fun-jewish-songs-book-1-00-44759", "Alfred Music"),
    direct_card("Jewish Folk and Holiday Songs — Easy Edition", "Piano arrangements designed for students in their first or second year of lessons.", "https://www.alfred.com/products/jewish-folk-and-holiday-songs-easy-edition-44-0946", "Alfred Music"),
    direct_card("ChordTime Piano Jewish Favorites", "Faber Piano Adventures Level 2B holiday and traditional melody repertoire.", "https://pianoadventures.com/product/chordtime-piano-jewish-favorites/", "Faber Piano Adventures"),
]
prayer_piano_books = [
    direct_card("The Big International Jewish Piano Book", "Voice and piano arrangements, with chords, including liturgical and traditional Jewish music.", "https://www.jwpepper.com/the-big-international-jewish-piano-book-10973419-593694/p", "J.W. Pepper"),
    direct_card("Jewish Songs Old and New", "Piano, voice and guitar songbook with traditional synagogue melodies and other Jewish songs.", "https://www.halleonard.com/product/361535/jewish-songs-old-and-new", "Hal Leonard"),
    direct_card("Simon Sargon — A Solo Collection, Volume II: Shabbat", "Piano and vocal arrangements of Shabbos settings for home study and weekday practice.", "https://www.halleonard.com/product/191035/simon-sargon-a-solo-collectionsimon-sargon-a-solo-collection", "Hal Leonard"),
    direct_card("High Holy Days Anthology, Volume I", "Published Rosh Hashanah and Yom Kippur prayer-song settings for piano, voice, guitar and lead sheet study; follow your own community’s nusach.", "https://www.halleonard.com/product/363736/high-holy-days-anthology-volume-ihigh-holy-days-anthology-volume-i", "Hal Leonard"),
    direct_card("The Ultimate Jewish Piano Book", "A broad piano/vocal collection spanning Jewish song traditions, including Shabbos melodies.", "https://www.jwpepper.com/ultimate-jewish-piano-book-5802095/p", "J.W. Pepper"),
    direct_card("Peace for the Sabbath (Shalom Aleichem)", "Purchase this piano and vocal sheet-music arrangement for personal practice; check format and licensing.", "https://www.oysongs.com/products/sheetmusic.cfm?sheetmusic_id=7047", "oySongs"),
]
fake_books = [
    direct_card("Your First Fake Book — Large Notation", "General repertoire in the key of C with large music notation and simplified chords. A useful introduction to reading lead sheets; not exclusively Jewish.", "https://www.halleonard.com/product/299529/your-first-fake-book-2nd-edition", "Hal Leonard"),
    direct_card("The Easy 3-Chord Fake Book", "General easy repertoire with large notation and reduced chords; not exclusively Jewish.", "https://www.halleonard.com/product/240388/the-easy-3-chord-fake-book", "Hal Leonard"),
    direct_card("The Jewish Fake Book", "Velvel Pasternak’s broad collection of lead sheets for weddings, simchas, holidays and traditional Jewish music; useful for piano or guitar.", "https://www.jwpepper.com/jewish-fake-book-5626080/p", "J.W. Pepper"),
    direct_card("The Complete Jewish Songbook", "A large lead-sheet collection with chord symbols for keyboard and guitar, including capo guidance.", "https://www.jwpepper.com/complete-jewish-songbook-5976058-1423162/p", "J.W. Pepper"),
    direct_card("Play It Simple — Kumzitz Classics", "A Jewish songbook from the music retailer, intended for developing keyboard and other instrumental skills.", "https://www.nigunmusic.com/play-it-simple-kumzitz-classics-book.html", "Nigun Music"),
    direct_card("Play It Simple — The Complete Note With Grace Collection", "A Jewish sheet-music collection including a keyboard chord chart. Check the edition and purchase authorized copies from the publisher.", "https://notewithgrace.com/collections/kumzitz-collections/products/play-it-simple-the-complete-note-with-grace-collection", "Note With Grace"),
]
jewish_piano_lessons = [
    direct_card("Torah Live — How to Play Piano", "A beginner piano course taught by a music educator in a Jewish learning setting.", "https://torahlive.com/courses/piano", "Torah Live"),
    direct_card("Five Weeks to Kumzits Piano", "Learn basic accompaniment and chords for Jewish music through a self-paced course aimed at teens and adults.", "https://playjewishmusic.com/5-weeks-to-kumzits-piano-course/", "Play Jewish Music"),
    direct_card("Jewish Piano &amp; Guitar Lessons", "Explore one-on-one instruction for piano or guitar, music theory and accompaniment; check teacher availability.", "https://playjewishmusic.com/lessons/", "Play Jewish Music"),
    direct_card("Simon Jewish Music Series", "Leveled piano books that build reading, keyboard skills and rhythm with Jewish repertoire.", "https://www.simonlandmusic.com/simon-jewish-music-series", "Simonland Music"),
    direct_card("Shir Piano Studio", "Piano technique, sight reading and traditional Jewish music instruction; visit the teacher’s site for details.", "https://shirpiano.com/about/", "Shir Piano Studio"),
    direct_card("Spicy Piano", "Intermediate accompaniment course for musicians who already know basic chords.", "https://playjewishmusic.com/spicy-piano/", "Play Jewish Music"),
]
music_reading = [
    direct_card("Free Note Reading — Staff and Clefs", "Learn how notes relate to the treble and bass clefs and white keys on the piano.", "https://www.musictheory.net/lessons/10", "MusicTheory.net — general music education"),
    direct_card("Free Rhythm &amp; Note Duration", "Learn to recognize common note lengths and practice simple rhythms.", "https://www.musictheory.net/lessons/11", "MusicTheory.net — general music education"),
    direct_card("Music Theory Lessons", "Free lessons in reading, scales, intervals and chords, for piano or guitar students of all backgrounds.", "https://www.musictheory.net/lessons", "MusicTheory.net — general music education"),
    direct_card("Simon Jewish Music — Student Lesson Book Level 1", "Start reading and practicing with Jewish repertoire in a structured keyboard method.", "https://www.simonlandmusic.com/product-page/student-lesson-book-level-1", "Simonland Music"),
    direct_card("Learn to Play Piano Activity Kit", "A Jewish music learning kit including Level 1 material and practice activities.", "https://www.simonlandmusic.com/product-page/learn-to-play-piano-activity-kit", "Simonland Music"),
    direct_card("Simon Jewish Music Levels 1–3", "Continue from first steps through progressively more challenging piano work.", "https://www.simonlandmusic.com/product-page/student-lesson-book-levels-1-2-and-3", "Simonland Music"),
]
def music_learning_section(anchor, title, items):
    return f'<h2 class="observance-title" id="{anchor}">{title}</h2>' + shop_dept_cards(items)
music_nav = """
<nav class="gift-buttons" aria-label="Jewish music learning and shopping">
  <a href="#big-note-piano">Big-Note &amp; Easy-to-Read Piano Favorites &rarr;</a>
  <a href="#play-jewish-music">Beginning Piano &rarr;</a>
  <a href="#beginning-guitar">Beginning Guitar &rarr;</a>
  <a href="#other-instruments">Learn Other Instruments &rarr;</a>
  <a href="#holiday-piano">Jewish Piano Music for Holidays &rarr;</a>
  <a href="#prayer-piano">Jewish Piano Music for Prayers &rarr;</a>
  <a href="#fake-books">Jewish Fake Books for Piano &amp; Guitar &rarr;</a>
  <a href="#read-play-music">Learning to Read &amp; Play Music in a Jewish Home &rarr;</a>
  <a href="#music-listening">Buy &amp; Listen to Jewish Music &rarr;</a>
</nav>
"""
music_learning_content = '<section class="wrap holiday-shop">' + '<p class="holiday-disclosure" style="text-align:center;font-size:18px"><strong>Make music a part of your Jewish home.</strong> Explore published sheet music, piano and guitar songbooks, lessons, and recordings. Practice instruments on weekdays and prepare melodies before Shabbos and Yom Tov. Follow your community’s halachic guidance.</p>' + music_nav + dept_disclosure + '<p class="holiday-disclosure">We link to publishers, music retailers, and independent instruction providers. Purchase or access materials through the provider and honor the applicable copyright and usage terms. No sheet music or recordings are hosted here. Direct retailer and learning links do not currently earn Bitachon Judaica a commission.</p>' + music_learning_section("big-note-piano","Big-Note &amp; Easy-to-Read Piano Favorites",big_note_piano) + '<p class="holiday-disclosure">Big-note editions use larger music notation and usually simpler arrangements. Easy piano and elementary editions vary in note size; check the publisher’s description and format before purchasing. For a very first lesson, start with a beginner method book below.</p>' + music_learning_section("holiday-piano","Jewish Piano Music for Holidays",holiday_piano_books) + music_learning_section("prayer-piano","Jewish Piano Music for Prayers",prayer_piano_books) + '<p class="holiday-disclosure">These are practice and study resources, not a recommendation to use instruments during Shabbos, Yom Tov or davening. Choose melodies and nusach consistent with your Rav and community.</p>' + music_learning_section("fake-books","Jewish Fake Books for Piano &amp; Guitar",fake_books) + '<p class="holiday-disclosure"><strong>What is a fake book?</strong> A lead-sheet collection that lists a song’s melody and chord symbols; a player reads the published melody and creates their own accompaniment. It is different from a fully arranged piano score.</p>' + music_learning_section("play-jewish-music","Beginning Piano — Learn to Play Jewish Music",jewish_piano_lessons[:5] + beginning_piano_methods + jewish_piano_lessons[5:]) + music_learning_section("beginning-guitar","Beginning Guitar — Chords, Reading &amp; Jewish Music",beginning_guitar_methods) + '<p class="holiday-disclosure">Pair a beginner guitar method with the Jewish fake books above once comfortable with basic chords. General methods are labeled separately from Jewish repertoire.</p>' + music_learning_section("other-instruments","Other Instruments — Violin, Flute, Clarinet, Ukulele, Accordion &amp; More",other_instruments) + '<h2 class="observance-title" id="read-play-music">Learning How to Read &amp; Play Music in a Jewish Home</h2><div style="max-width:860px;margin:0 auto 20px;padding:18px;border:1px solid #d6c8a6;border-radius:10px;background:#faf7ef;color:#203F69;font:400 17px/1.6 Jost,Arial,sans-serif;text-align:left"><strong>Start with four simple skills:</strong><ol style="margin:8px 0 0;padding-left:24px"><li>Identify the piano keys and learn the treble and bass clefs.</li><li>Count steady rhythms and practice simple note reading.</li><li>Learn basic major and minor chords, then try reading a lead sheet in a book you own.</li><li>Choose an age-appropriate lesson or music teacher and practice a little each weekday.</li></ol></div>' + shop_dept_cards(music_reading) + '<h2 class="observance-title" id="music-listening">Buy Music &amp; Listening Devices</h2>' + shop_dept_cards(music_items[:4]) + dept_section("Streaming Services &amp; Players", music_items[4:]) + dept_end + '</section>'
page("jewish-music.html","Jewish Music",hero("Listen, play &amp; learn","Jewish Music","Piano and guitar music, Jewish songs, learning resources, and family listening.")+music_learning_content)

education_letters = [
    mt_card("Magnetic Hebrew Alphabet Kit", "Practice letters and sounds; suitable for Hebrew learners of different ages.", "products/magnetic_hebrew_alphabet_kit"),
    mt_card("Alef-Beis Blocks and Train Set", "Hands-on letter learning through wooden blocks and play.", "products/alef-bet-blocks-and-train-set"),
    mt_card("Personalized Hebrew Name Puzzle", "Learn to recognize Hebrew letters in a child’s own name.", "products/personalized_hebrew_name_puzzle"),
    direct_card("Alef-Beis &amp; Rashi Script Materials","Classroom flashcards, charts, script and reading aids.", "https://yeshivasupplies.com/aleph-bais-learning-materials/", "Yeshiva Supplies"),
]
education_middos = [
    mt_card("It's a Mitzvah! Board Book", "Introduce little children to kindness and everyday good deeds.", "products/its-a-mitzvah-board-book"),
    mt_card("It's a Mitzvah! Baby Book", "A first introduction to mitzvos, respect and doing good.", "products/its-a-mitzvah-baby-book"),
    direct_card("Journey to the Land of Anger", "An illustrated children’s story about middos and derech eretz.", "https://menuchapublishers.com/products/journey-to-the-land-of-anger", "Menucha Publishers"),
    direct_card("Brachos, Middos &amp; Mitzvos", "Explore stickers, posters, good-deed charts and learning resources.", "https://yeshivasupplies.com/brochos-middos-mitzvos/", "Yeshiva Supplies"),
]
education_posters = [
    mt_card("Colorful Alef-Beis Poster", "A bright personalized Hebrew alphabet chart for a child’s room.", "products/personalized-alef-bet-colorful"),
    direct_card("Jewish Classroom Posters", "Hebrew alphabet, holidays, parsha, maps and classroom displays.", "https://www.tjssc.com/jewish-israeli-classroom-posters/", "Benny's Educational Toys"),
]
education_play = [
    mt_card("Jewish Holiday Activity Book", "Interactive cloth book introducing the holidays through play.", "products/jewish-holiday-book"),
    mt_card("Soft Shabbos Play Set", "Pretend-play Shabbos meal for young children.", "products/soft-shabbat-play-set-ages-3"),
    mt_card("JET Jewish Educational Toys", "Explore games, puzzles, play sets and Jewish educational activities.", "collections/jet"),
    mt_card("Jewish Toys, Games &amp; Crafts", "Activities for home, classroom and Yom Tov.", "collections/toys-and-crafts"),
]
education_torah = [
    mt_card("Jewish Books", "Books for children, adults and family learning.", "collections/jewish-books"),
    direct_card("Chumash with Rashi", "Compare Torah text and commentary editions for different levels of study.", "https://korenpub.com/collections/humash-rashi", "Koren Publishers"),
    direct_card("The Steinsaltz Chumash", "Hebrew and English Torah text and explanatory commentary.", "https://korenpub.com/collections/hebrew-english-humash/products/the-steinsaltz-humash-2nd-editionhardcoverlarge", "Koren Publishers"),
]
page("jewish-learning.html","Jewish Learning &amp; Education",hero("Learn, grow and discover","Jewish Learning &amp; Education","Resources for children, teens, adults, families, teachers and Jewish schools.")+'<section class="wrap holiday-shop">'+'<nav class="gift-buttons" aria-label="Learning tools"><a href="/jewish-listening.html#spoken-hebrew">Listen &amp; Learn Conversational Hebrew &rarr;</a><a href="/jewish-flash-cards.html">Free Jewish Flash Cards &rarr;</a><a href="/shop-flash-cards.html">Buy Jewish Flash Cards &rarr;</a></nav>'+dept_disclosure+dept_section("Alef-Beis &amp; Hebrew",education_letters)+dept_section("Middos, Brachos &amp; Mitzvos",education_middos)+dept_section("Learning Posters &amp; Classroom Charts",education_posters)+dept_section("Educational Games &amp; Holiday Activities",education_play)+dept_section("Torah, Seforim &amp; Jewish Books",education_torah)+'<p><a class="holiday-all" href="/books.html">Explore Seforim &amp; Jewish Books &rarr;</a></p><p><a class="holiday-all" href="/jewish-schools.html">Jewish schools and teacher resources &rarr;</a></p><p><a class="holiday-all" href="/bulk.html">Bulk orders for schools and groups &rarr;</a></p>'+dept_end+'</section>')


# A community service, deliberately separate from the affiliate shopping program.
charities = [
    ("ChesedChicago (Chicago Chesed Fund)", "Local food, household essentials, and family assistance.", "https://www.chesedchicago.org/donate", "Chicago area"),
    ("Maot Chitim of Greater Chicago", "Shabbos and Yom Tov food assistance for local families.", "https://maotchitim.org/", "Chicago area"),
    ("Jewish United Fund", "Jewish community services and support for people in need.", "https://www.juf.org/donor-resources/", "Chicago area"),
    ("Chai Lifeline", "Support for children and families experiencing serious illness.", "https://www.chailifeline.org/support", "Health and family support"),
    ("Hatzalah", "Volunteer emergency medical services; choose a participating local branch.", "https://hatzalah.org/donate/", "Emergency medical care"),
    ("Colel Chabad", "Food assistance and other humanitarian services for people in Israel.", "https://colelchabad.org/ways-to-give/", "Israel and food assistance"),
    ("American Friends of Yad Eliezer / B'ezri", "Food support for struggling families in Israel.", "https://www.bezri.org/program_info.php?program_id=1", "Israel and food assistance"),
    ("Partners in Torah", "Torah study and Jewish learning opportunities.", "https://partnersintorah.org/donate", "Jewish education"),
]
charity_cards = "".join(
    f'<article class="charity-card"><span class="charity-kind">{category}</span><h2>{name}</h2><p>{description}</p><a href="{url.replace("&","&amp;")}" target="_blank" rel="external noopener">Visit donation page &rarr;</a></article>'
    for name,description,url,category in charities
)
maaser_values = """
<div class="charity-disclaimer" style="background:#faf6eb;border-color:#d9c79b;text-align:center">
  <h2 style="color:#203F69;font:600 25px/1.3 Jost,Arial,sans-serif;margin:0 0 10px">Our Commitment to Tzedakah</h2>
  <p style="margin:0 0 10px">Inspired by Torah values and the practice of maaser kesafim, our intention, bli neder (without a vow), is to set aside 10% of Bitachon Judaica's net profits for Jewish charitable causes in Chicago, Jerusalem and beyond, as profits become available and with guidance from our Rav.</p>
  <p style="margin:0;font-size:15px">This is our own giving intention, not a donation collected from shoppers or a purchase-linked fundraising promotion. No charitable partnership or past donation is implied.</p>
</div>
"""
charity_content = """
<section class="wrap charity-directory">""" + maaser_values + """
  <p class="charity-intro"><strong>Maaser kesafim</strong> is the Jewish practice of setting aside a tenth of eligible earnings for tzedakah. Please ask your own Rav for guidance on how to calculate maaser and which donations qualify. You can also give a donation of any amount.</p>
  <p class="charity-disclaimer">These are independent organizations. All gifts are made directly through their websites. Bitachon Judaica does not collect donations, receive commissions, or claim a partnership with these organizations. For tax deductibility, check with the organization or your tax adviser.</p>
  <nav class="gift-buttons" aria-label="Suggest a charity"><a href="/jewish-schools.html#add-school-title">Add Your Favorite Jewish School or Charity &rarr;</a><a href="/shul-directory.html#shul-suggest">Add Your Favorite Shul &rarr;</a></nav>
  <div class="charity-grid">""" + charity_cards + """</div>
  <div class="charity-resources"><a href="https://outorah.org/p/50046" target="_blank" rel="external noopener">Learn more about giving maaser</a><span>•</span><a href="https://www.irs.gov/charities-non-profits/search-for-tax-exempt-organizations" target="_blank" rel="external noopener">Verify nonprofit status</a></div>
  <p><a class="collection-link" href="/shul-directory.html">Donate to Your Favorite Shul &rarr;</a></p>
  <p><a class="collection-link" href="/shop.html">Return to shopping &rarr;</a></p>
</section>
"""
page("tzedakah.html", "Tzedakah &amp; Maaser", hero("Giving back", "Tzedakah &amp; Maaser", "A directory of Jewish organizations you can support directly.") + charity_content)

# Independent educational resources. None of these links earns a commission.
def resource_grid(items, cta="Visit resource"):
    return '<div class="charity-grid">' + "".join(
        f'<article class="charity-card"><span class="charity-kind">{kind}</span><h2>{title}</h2><p>{description}</p><a href="{url.replace("&", "&amp;")}" target="_blank" rel="external noopener">{cta} &rarr;</a></article>'
        for kind, title, description, url in items
    ) + '</div>'


# Independent listening links, not hosted audio.
listening_hebrew = [
    ("Everyday Hebrew", "Conversational Hebrew", "Listen to everyday conversations and follow the English translations. A free sample is available; additional lessons may require an account.", "https://www.hebrewpod101.com/hebrew-conversation/"),
    ("Absolute beginner", "Survival Hebrew", "Short lessons in useful phrases and practical conversations. Provider offers free access to this pathway; registration may be required.", "https://www.hebrewpod101.com/survival-pathway/"),
    ("Audio practice", "Beginner Hebrew Podcast", "Hear native speakers and practice phrases at your own pace. Selected episodes are free.", "https://www.hebrewpod101.com/hebrew-podcast/"),
]
listening_food = [
    ("Before eating", "Food Brachos — listen to all six", "Learn HaMotzi, Mezonos, HaGafen, HaEtz, HaAdamah and Shehakol, plus the handwashing blessing.", "https://www.chabad.org/multimedia/music_cdo/aid/5618140/jewish/Food-Blessings-Audio.htm"),
    ("After eating", "Birkat HaMazon — Bentching", "The Shabbos Table Companion includes the full Grace After Meals as well as Kiddush and Havdalah.", "https://www.chabad.org/multimedia/media_cdo/aid/265769/jewish/Shabbat-Table-Songs.htm"),
    ("After eating", "Al HaMichya", "Hear the after-blessing and read the text and transliteration, including variations for wine and special fruits.", "https://www.chabad.org/library/article_cdo/aid/136675/jewish/Al-Hamichyah-The-After-Blessing-on-Special-Foods.htm"),
    ("Before &amp; after eating", "Food blessing guide", "Find the correct brachos, audio and text, including Borei Nefashos.", "https://www.chabad.org/library/article_cdo/aid/278538/jewish/Blessings-Prayers.htm"),
]
listening_prayers = [
    ("Daily prayer", "Morning blessings &amp; daily Tefillah", "Hear Modeh Ani, Asher Yatzar, Birchos HaTorah and the prayers for morning, afternoon and evening in Hebrew.", "https://www.chabad.org/multimedia/music_cdo/aid/4463508/jewish/Tefillah-Audio.htm"),
    ("Daily prayer", "The Complete Shema", "Listen to the Shema and practice the words using your family's nusach.", "https://www.chabad.org/multimedia/music_cdo/aid/5101067/jewish/The-Complete-Shema-Prayer.htm"),
    ("Daily words of prayer", "Tehillim — Psalms in Hebrew", "Choose a chapter and listen to its Hebrew recitation.", "https://www.chabad.org/multimedia/music_cdo/aid/3995914/jewish/Tehillim-Audio.htm"),
    ("Shabbos preparation", "Kiddush, Bentching &amp; Havdalah", "Practice the Shabbos table prayers on weekdays before Shabbos.", "https://www.chabad.org/multimedia/media_cdo/aid/265769/jewish/Shabbat-Table-Songs.htm"),
    ("Additional prayers", "Listen to Liturgy", "Explore blessings, daily prayers, Shabbos and additional recordings.", "https://www.chabad.org/multimedia/music_cdo/aid/888516/jewish/Liturgy.htm"),
]
listening_page = '<section class="wrap charity-directory"><p class="charity-intro">Listen, read along and repeat at your own pace. Start with a few minutes each weekday.</p><nav class="gift-buttons" aria-label="Find listening lessons"><a href="#spoken-hebrew">Conversational Hebrew</a><a href="#food-brachos">Food Brachos</a><a href="#important-prayers">Important Prayers</a><a href="/jewish-flash-cards.html">Jewish Flash Cards</a></nav><h2 id="spoken-hebrew" class="observance-title">Learn to Speak Conversational Hebrew</h2>' + resource_grid(listening_hebrew, "Listen &amp; learn") + '<h2 id="food-brachos" class="observance-title">Listen &amp; Learn Brachos for Food</h2>' + resource_grid(listening_food, "Listen &amp; learn") + '<h2 id="important-prayers" class="observance-title">Listen &amp; Learn Important Hebrew Prayers</h2>' + resource_grid(listening_prayers, "Listen &amp; learn") + '<p class="charity-disclaimer">Audio is provided by independent external sites, not hosted by Bitachon Judaica. These are noncommissioned community resources; some language courses offer optional paid lessons. Follow your family’s nusach and ask your Rav which blessing to say and how to practice sacred names. Use electronic lessons on weekdays, not Shabbos or Yom Tov.</p><p><a class="collection-link" href="/jewish-flash-cards.html">Practice with Jewish Flash Cards &rarr;</a></p><p><a class="collection-link" href="/#discover-jewishness">Return to Discover Your Jewishness &rarr;</a></p></section>'
page("jewish-listening.html", "Listen &amp; Learn Hebrew &amp; Prayers", hero("Learning by listening", "Listen &amp; Learn Hebrew &amp; Prayers", "Conversational Hebrew, food brachos and essential daily prayers.") + listening_page)

# Original bite-sized educational prompts; tap/click or keyboard-open to reveal.
flash_sets = [
    ("alef-beis", "Beginning Hebrew — Alef-Beis", "Recognize the Hebrew letters. Hebrew is read from right to left.", [
        ("א", "Alef — often silent on its own."), ("בּ", "Bet — b as in book."), ("ב", "Vet — v as in vine."), ("ג", "Gimel — g as in gold."), ("ד", "Dalet — d as in door."), ("ה", "He — h as in hello."), ("ו", "Vav — usually v, also used with vowel marks."), ("ז", "Zayin — z as in zebra."), ("ח", "Chet — a throaty ch sound."), ("ט", "Tet — t as in time."), ("י", "Yud — y as in yes; also used with vowels."), ("כּ", "Kaf — k as in key."), ("ל", "Lamed — l as in lamp."), ("מ", "Mem — m as in moon."), ("נ", "Nun — n as in night."), ("ס", "Samech — s as in sun."), ("ע", "Ayin — often silent in modern Israeli Hebrew."), ("פּ", "Pe — p as in pen."), ("צ", "Tsadi — ts as in cats."), ("ק", "Kuf — k as in king."), ("ר", "Resh — r sound."), ("שׁ", "Shin — sh as in shop."), ("שׂ", "Sin — s as in sun."), ("ת", "Tav — t in modern Hebrew; varies by tradition."), ("ך ם ן ף ץ", "Final forms of kaf, mem, nun, pe and tsadi, used at the end of words.")
    ]),
    ("spoken-hebrew", "Learn to Speak Hebrew — Everyday Conversation", "Read aloud, reveal the meaning, then listen to native speakers.", [
        ("שָׁלוֹם", "Shalom — hello, goodbye, or peace."), ("בּוֹקֶר טוֹב", "Boker tov — good morning."), ("עֶרֶב טוֹב", "Erev tov — good evening."), ("לַיְלָה טוֹב", "Layla tov — good night."), ("תּוֹדָה", "Todah — thank you."), ("תּוֹדָה רַבָּה", "Todah rabah — thank you very much."), ("בְּבַקָּשָׁה", "Bevakashah — please or you're welcome."), ("סְלִיחָה", "Slichah — excuse me or sorry."), ("כֵּן", "Ken — yes."), ("לֹא", "Lo — no."), ("מָה שְׁלוֹמְךָ?", "Ma shlomcha? — how are you? (to a man)"), ("מָה שְׁלוֹמֵךְ?", "Ma shlomech? — how are you? (to a woman)"), ("בְּסֵדֶר", "Beseder — okay, fine."), ("אֵיפֹה?", "Eifo? — where?"), ("כַּמָּה זֶה עוֹלֶה?", "Kamah zeh oleh? — how much does this cost?"), ("אֲנִי לֹא מֵבִין / מְבִינָה", "Ani lo mevin / mevinah — I do not understand (male / female speaker).")
    ]),
    ("brachos", "Brachos &amp; Food Blessings", "Match the basic blessing names to common foods. Actual brachos depend on ingredients, preparation and circumstances; ask your Rav.", [
        ("Bread made from the five grains?", "HaMotzi — for ordinary bread."), ("Typical cake or crackers?", "Mezonos — for many grain foods other than bread; exceptions apply."), ("Wine or grape juice?", "HaGafen — blessing on the vine."), ("An apple?", "HaEtz — the fruit of the tree."), ("A carrot?", "HaAdamah — produce of the ground."), ("Plain water when thirsty?", "Shehakol — blessing for many drinks and other foods."), ("What is bentching?", "Birkat HaMazon — grace after a bread meal, when required."), ("What is Al HaMichya?", "An after-blessing on certain grain foods; there are variants for wine and special fruits."), ("What is Borei Nefashos?", "An after-blessing for many other foods and drinks when required.")
    ]),
    ("jewish-life", "How to Live Jewish — Everyday Mitzvos, Middos &amp; Prayer", "Learn essential concepts, then use the beginner guides and trusted Torah resources for details.", [
        ("Bitachon", "Trust in Hashem."), ("Tzedakah", "Giving to those in need and worthy charitable causes."), ("Maaser Kesafim", "The practice of setting aside a tenth of qualifying income for tzedakah; ask a Rav about the details."), ("Chesed", "Acts of lovingkindness."), ("Middos", "Character traits; cultivate patience, kindness and honesty."), ("Derech Eretz", "Respectful and appropriate behavior toward others."), ("Modeh Ani", "A short prayer of gratitude upon waking."), ("Shema", "A central declaration of Hashem's oneness."), ("Asher Yatzar", "A blessing thanking Hashem for the body's functioning, recited after using the restroom."), ("Tefillah", "Prayer."), ("Tehillim", "The Book of Psalms."), ("Mezuzah", "A kosher parchment with Torah passages, placed on a qualifying doorway."), ("Tallis", "A prayer garment with tzitzis."), ("Tefillin", "Sacred boxes containing Torah passages, worn for the mitzvah according to halacha."), ("Shmiras halashon", "Guarding one's speech."), ("Hachnasas orchim", "Welcoming guests.")
    ]),
    ("shabbos-kosher", "Shabbos &amp; Keeping Kosher", "These cards are learning prompts, not a complete halachic guide.", [
        ("When does Shabbos begin and end?", "Use your local zmanim: prepare before Friday sunset and follow your community's Saturday night end time."), ("Kiddush", "Sanctifying Shabbos or Yom Tov over wine or grape juice according to halacha."), ("Havdalah", "The ceremony separating Shabbos or Yom Tov from the weekday."), ("Challah", "A traditional Shabbos bread; the word also refers to the mitzvah of separating a portion of dough."), ("Hechsher", "A kosher certification mark. Verify the exact product and reliable certifier."), ("Fleishig", "Meat."), ("Milchig", "Dairy."), ("Pareve", "Neither meat nor dairy, subject to halachic preparation and equipment rules."), ("Kashering", "Preparing eligible utensils or equipment for kosher use according to halacha. Ask a Rav first.")
    ]),
    ("holidays", "Jewish Holidays &amp; Observances", "Match each holiday to its meaning or practice.", [
        ("Rosh Hashanah", "Jewish New Year, a time of judgment and prayer; shofar is sounded according to halacha."), ("Yom Kippur", "Day of Atonement; fasting and prayer for those required to fast."), ("Sukkos", "Festival of booths; the sukkah and four species are central mitzvos."), ("Simchas Torah", "Celebrating the completion and renewal of the annual Torah reading cycle."), ("Chanukah", "Eight-day festival commemorating the rededication of the Temple; lights are kindled."), ("Purim", "Commemorates the salvation told in Megillas Esther."), ("Pesach", "Commemorates the Exodus from Egypt; the seder and matzah are central."), ("Shavuos", "Festival celebrating the giving of the Torah."), ("Tisha B'Av", "A fast and mourning day commemorating the destruction of the Temples.")
    ]),
]
def flash_card(question, answer):
    hebrew = bool(re.search(r"[֐-׿]", question))
    attrs = ' lang="he" dir="rtl"' if hebrew else ""
    return f'<details class="study-flash-card"><summary><span class="flash-question"{attrs}>{html.escape(question)}</span><span class="flash-reveal">Tap to reveal answer <span aria-hidden="true">+</span></span></summary><div class="flash-answer"><strong>Answer</strong><p>{html.escape(answer)}</p></div></details>'

flash_nav = '<nav class="gift-buttons" aria-label="Jewish flash card topics">' + ''.join(f'<a href="#{anchor}">{title.split(" — ")[0]}</a>' for anchor,title,_,_ in flash_sets) + '</nav>'
flash_body = '<section class="wrap charity-directory"><p class="charity-intro">Choose a topic. Think of the answer, then tap the card to reveal it. Tap again to hide it. Practice for a few minutes every weekday.</p><nav class="gift-buttons" aria-label="Buy physical flash cards"><a href="/shop-flash-cards.html#buy-card-sets">Buy Printed Jewish Flash Cards &amp; Learning Sets &rarr;</a></nav><p class="charity-intro">The practice cards below are free. To order physical or printable sets for home or school, use the Buy button above.</p>' + flash_nav + '<p><a class="collection-link" href="/jewish-listening.html">Listen &amp; Learn Hebrew &amp; Prayers &rarr;</a></p>'
for anchor, title, intro, cards in flash_sets:
    flash_body += f'<section class="flash-deck"><h2 id="{anchor}" class="observance-title">{title}</h2><p class="flash-intro">{intro}</p><div class="study-flash-grid">' + ''.join(flash_card(q,a) for q,a in cards) + '</div></section>'
flash_body += '<nav class="gift-buttons" aria-label="Buy cards after practicing"><a href="/shop-flash-cards.html#buy-card-sets">Buy Your Own Jewish Flash Cards &rarr;</a></nav><p class="charity-disclaimer">Use these introductory cards for study; ask a Rav about halachic questions, your nusach and individual situations. Children can practice with an adult. For complete lessons, follow the linked learning resources. Do not use electronic flash cards on Shabbos or Yom Tov.</p><p><a class="collection-link" href="/begin-keeping-kosher.html">Begin keeping kosher &rarr;</a> &nbsp; <a class="collection-link" href="/begin-keeping-shabbos.html">Begin keeping Shabbos &rarr;</a></p><p><a class="collection-link" href="/#discover-jewishness">Return to Discover Your Jewishness &rarr;</a></p></section>'
page("jewish-flash-cards.html", "Jewish Flash Cards", hero("Tap, learn and remember", "Jewish Flash Cards", "Hebrew letters, spoken Hebrew, brachos, Jewish life, Shabbos, kosher and holidays.") + flash_body)
# Buy physical flash cards directly from verified educational retailers.
flash_letters = [
    direct_card("Aleph Bet Flash Cards", "43 cards with Hebrew letters and pronunciation guidance.", "https://www.tjssc.com/aleph-bet-flash-cards/", "Benny's Educational Toys"),
    direct_card("Jumbo Aleph Bet Flash Cards", "Large-format 32-card deck for group or classroom practice.", "https://www.tjssc.com/jumbo-aleph-bet-flash-cards/", "Benny's Educational Toys"),
    direct_card("Laminated Hebrew Script &amp; Type Flash Cards", "Large reusable cards for printed and handwritten Hebrew forms.", "https://www.tjssc.com/laminated-hebrew-aleph-bet-script-type-flash-cards/", "Benny's Educational Toys"),
    direct_card("Heavy-Duty Hebrew Flash Cards", "Durable plastic cards for repeated letter practice.", "https://www.tjssc.com/heavy-duty-hebrew-aleph-bet-plastic-flash-cards/", "Benny's Educational Toys"),
    direct_card("Aleph Bet Flash Cards with Vowel Wheel", "Practice combining Hebrew letters with different vowel sounds.", "https://www.tjssc.com/large-aleph-bet-flash-cards-letters-with-vowel-wheel/", "Benny's Educational Toys"),
    direct_card("Electronic Alef Beis Flash Cards", "Mitzvah Family electronic learning toy; check language and battery details before buying.", "https://judaicasquare.com/products/electronic-alef-beis-flash-cards", "Judaica Square"),
    direct_card("Torah Aura Alef Bet Flash Cards", "Hebrew consonants and vowels with transliteration on the reverse.", "https://torahaura.com/products/alef-bet-flash-cards", "Torah Aura Productions"),
    direct_card("Torah Aura Jumbo Alef Bet Flash Cards", "Large-format cards with pronunciation guides on the back.", "https://torahaura.com/products/jumbo-alef-bet-flash-cards", "Torah Aura Productions"),
]
flash_jewish = [
    direct_card("Brachot Picture Learning Cards", "Six large food-blessing illustrations for home or classroom teaching.", "https://www.tjssc.com/blessings-brachot-picture-set/", "Benny's Educational Toys"),
    direct_card("Mitzvah Colors Card Game", "A card-based activity for learning Jewish holiday symbols and colors.", "https://judaicasquare.com/products/mitzvah-colors-card-game", "Judaica Square"),
    direct_card("Ober Chuchim — Tannaim and Amoraim", "Study the sages with a Jewish learning card deck.", "https://www.toys2discover.com/collections/jewish-games/products/ober-chuchim-tannaim-and-amoraim", "Toys 2 Discover"),
    direct_card("Ober Chuchim — Books of Tanach", "Learn about the books of Tanach through cards.", "https://www.toys2discover.com/collections/jewish-games/products/ober-chuchim-books-of-tnach", "Toys 2 Discover"),
    direct_card("Ober Chuchim — Talmud Bavli", "A Gemara-themed flash-card set.", "https://www.toys2discover.com/collections/jewish-games/products/ober-chuchim-shas", "Toys 2 Discover"),
    direct_card("Ober Chuchim — Beis Hamikdosh", "A Jewish learning deck on the Beis Hamikdosh.", "https://www.toys2discover.com/collections/jewish-games/products/copy-of-ober-chuchim-beis-hamikdosh", "Toys 2 Discover"),
]
flash_printables = [
    direct_card("Essential Hebrew Vocabulary Flash Cards", "Printable vocabulary decks covering everyday words; purchase, download and print at home within the seller's license.", "https://hamotzipress.com/products/essential-hebrew-vocabulary-flashcards", "Hamotzi Press"),
    direct_card("Hebrew Word Flashcards", "Downloadable word-reading sets to print at home or for class according to the publisher's license.", "https://torahaura.com/products/hebrew-word-flashcards", "Torah Aura Productions"),
]
page("shop-flash-cards.html", "Buy Jewish Flash Cards", hero("Learning at home and in the classroom", "Buy Jewish Flash Cards", "Hebrew letters, vocabulary, brachos and Torah learning sets for all ages.") + '<section class="wrap holiday-shop"><h2 class="observance-title" id="buy-card-sets">Choose Cards to Buy</h2><p class="charity-intro">Choose a set and press its Buy button. The seller opens in a new tab so you can view photos, current prices and order directly.</p><nav class="gift-buttons" aria-label="Choose a type of flash card"><a href="#buy-hebrew">Hebrew Letter Cards</a><a href="#buy-jewish">Jewish Learning &amp; Brachos Cards</a><a href="#buy-printable">Printable Hebrew Cards</a></nav>'+dept_disclosure+'<h2 class="observance-title" id="buy-hebrew">Alef-Beis &amp; Hebrew Reading (Physical Cards)</h2>'+shop_dept_cards(flash_letters,"Buy from retailer")+'<h2 class="observance-title" id="buy-jewish">Jewish Learning, Brachos &amp; Torah (Physical Cards and Games)</h2>'+shop_dept_cards(flash_jewish,"Buy from retailer")+'<h2 class="observance-title" id="buy-printable">Printable Hebrew Vocabulary (Digital Downloads)</h2>'+shop_dept_cards(flash_printables,"Buy digital download")+'<p class="holiday-disclosure">Check the retailer for actual product photos, current stock, language, age guidance and shipping. Digital downloads are marked separately; physical sets are purchased and fulfilled by the listed seller.</p><nav class="gift-buttons" aria-label="Free practice"><a href="/jewish-flash-cards.html">Try Free Interactive Jewish Flash Cards &rarr;</a><a href="/jewish-listening.html">Listen &amp; Learn Hebrew &amp; Prayers &rarr;</a></nav>'+dept_end+'</section>')


tefillah_links = [
    ("Daily tefillah", "Online Siddur — choose your nusach", "Choose your tradition, including Ashkenaz, Sefard, Edot HaMizrach and Chabad.", "https://www.sefaria.org/texts/Liturgy"),
    ("Daily tefillah", "Weekday Siddur — Ashkenaz", "Shacharis, Mincha and Maariv in Hebrew and available translations.", "https://www.sefaria.org/Siddur_Ashkenaz%2C_Weekday"),
    ("Daily reading", "Today's Tehillim", "Read the current daily portion of Psalms through Chabad.org.", "https://www.chabad.org/dailystudy/tehillim.htm"),
    ("Zmanim", "MyZmanim", "Enter your ZIP code or city to find local halachic times for prayer and observance.", "https://www.myzmanim.com/search.aspx?lang=en"),
    ("Daily Torah", "Daily Torah Study", "Explore the daily Chumash, Tehillim, Tanya, Rambam and study schedule on Chabad.org.", "https://www.chabad.org/dailystudy/default_cdo/jewish/Daily-Study.htm"),
    ("Daily Gemara", "All Daf — OU", "Find the Daf Yomi learning schedule and daily shiurim.", "https://alldaf.org/"),
    ("Torah classes", "TorahAnytime", "Browse Torah shiurim, parsha talks, classes and live learning.", "https://torahanytime.com/"),
    ("Torah classes", "OU Torah", "Learn parsha, halacha, mishnah, Gemara and more.", "https://outorah.org/"),
]
jewish_thought_links = [
    ("Machshava &amp; hashkafa", "OU Torah — Jewish Thought", "Browse Torah perspectives, Jewish worldview and thought-provoking lessons.", "https://outorah.org/search?topics=Machshava"),
    ("Jewish philosophy", "Sefaria — Jewish Thought", "Explore classic works of Jewish philosophy, including Duties of the Heart and the Kuzari.", "https://www.sefaria.org/texts/Jewish%20Thought"),
    ("Middos &amp; mussar", "Sefaria — Musar", "Study Jewish ethical texts, character development and spiritual growth.", "https://www.sefaria.org/texts/Musar"),
    ("Jewish thought", "Rabbi Sacks — Jewish Thought", "Explore teachings on Jewish identity, faith and Jewish life from the official Rabbi Sacks Legacy.", "https://rabbisacks.org/jewish-thought/"),
    ("Weekly parsha", "Covenant &amp; Conversation", "Read a weekly Torah commentary and family-friendly editions from the Rabbi Sacks Legacy.", "https://rabbisacks.org/covenant-conversation/"),
    ("Personal growth", "What Is Mussar? — Chabad", "An introduction to Jewish ethical study and the Mussar movement.", "https://www.chabad.org/library/article_cdo/aid/5198628/jewish/What-Is-Mussar.htm"),
]
jewish_shiurim_links = [
    ("Torah lectures", "TorahAnytime", "Browse Torah talks, classes by topic and speaker, and live events.", "https://torahanytime.com/"),
    ("Audio, video &amp; text", "YU Torah Online", "Find shiurim on parsha, halacha, Gemara and Jewish thought.", "https://www.yutorah.org/"),
    ("Daily Daf Yomi", "All Daf", "Daily Gemara learning through the Orthodox Union.", "https://alldaf.org/"),
    ("Torah study", "OU Torah", "Explore Torah classes, parsha, halacha, mussar and Jewish thought.", "https://outorah.org/"),
    ("Daily learning", "Chabad Daily Torah Study", "Daily Chumash, Tehillim, Tanya, Rambam and other study schedules.", "https://www.chabad.org/dailystudy/default_cdo/jewish/Daily-Study.htm"),
    ("Short shiurim", "YU Torah — Five Minute Parsha", "Short weekly Torah talks for a busy day.", "https://www.yutorah.org/series/Five-Minute-Parsha/"),
]
tefillah_content = '<section class="wrap charity-directory"><p class="charity-intro">Make a little time every day for <strong>tefillah (prayer), Tehillim and Torah learning</strong>. These independent resources include daily readings and classes that are updated by their respective providers.</p><p class="charity-disclaimer">Choose the nusach, minhag and learning guidance appropriate to your family and community. For halachic questions, consult your Rav. These links are a community service, not affiliate shopping links.</p>' + '<nav class="gift-buttons" aria-label="Jump to learning resources"><a href="/jewish-listening.html#food-brachos">Listen to Brachos &amp; Prayers</a><a href="/jewish-flash-cards.html">Jewish Flash Cards</a><a href="#daily-tefillah">Daily Tefillah &amp; Torah</a><a href="#jewish-thought">Jewish Thought &amp; Mussar</a><a href="#jewish-shiurim">Jewish Shiurim</a></nav><h2 class="observance-title" id="daily-tefillah">Daily Tefillah &amp; Torah Learning</h2>' + resource_grid(tefillah_links) + '<h2 class="observance-title" id="jewish-thought">Jewish Thought, Hashkafa &amp; Mussar</h2>' + resource_grid(jewish_thought_links) + '<h2 class="observance-title" id="jewish-shiurim">Jewish Shiurim &amp; Torah Classes</h2>' + resource_grid(jewish_shiurim_links) + '<p><a class="collection-link" href="/#discover-jewishness">Return to Discover Your Jewishness &rarr;</a></p></section>'
page("tefillah-torah.html", "Tefillah &amp; Torah Learning", hero("Connect with Hashem", "Tefillah &amp; Torah Learning", "Daily prayer, Tehillim, Torah study and shiurim.") + tefillah_content)

kosher_education = [
    ("Start here", "What does kosher mean?", "Learn about kosher food, permitted ingredients and keeping meat and dairy separate from the Orthodox Union.", "https://oukosher.org/what-is-kosher/"),
    ("Kosher kitchen", "Kashering your kitchen — cRc", "Read the Chicago Rabbinical Council's practical guidance on utensils and appliances. Consult your Rav before making changes.", "https://consumer.crckosher.org/consumer/kashering/"),
    ("Consumer guides", "STAR-K consumer resources", "Kosher product information, alerts, appliances, educational articles and rabbinic guidance.", "https://www.star-k.org/consumers"),
]
kosher_symbols = [
    ("Official visual directory", "cRc — Acceptable Kashrus Agencies", "See the Chicago Rabbinical Council’s current recommendations and actual certification symbols. Review any notes and restrictions.", "https://consumer.crckosher.org/acceptable-kashrus-agencies/"),
    ("Official symbol guide", "OU — Orthodox Union", "View the OU certification marks and explanations for meat, dairy, pareve, fish and Pesach.", "https://oukosher.org/blog/industrial-kosher/all-ou-symbols-explained/"),
    ("Official symbol guide", "OK Kosher", "See illustrated certification marks and their designations, including dairy equipment, Cholov Yisroel and Pas Yisroel.", "https://www.ok.org/consumers/kosher-basics/the-kosher-symbols-clarified/"),
    ("Official product database", "OU Kosher Product Search", "Check specific products and current certification information before purchasing.", "https://oukosher.org/product-search/"),
]
kosher_food = [
    ("Direct retailer — no commission", "Broadway Basketeers", "Explore kosher gift baskets and food gifts shipped directly by the retailer. Check certification and contents for each basket.", "https://www.broadwaybasketeers.com/products/kosher-gift-baskets"),
    ("Direct retailer — no commission", "Kosherbyte", "Explore kosher food gifts, mishloach manot, Passover gifts, snacks and shelf-stable groceries.", "https://kosherbyte.com/"),
    ("Direct retailer — no commission", "Kosherbyte Purim Gifts", "Browse mishloach manot gifts directly from the retailer. Verify the current certification of the contents.", "https://kosherbyte.com/Purim-Shalach-Manot_c_19.html"),
    ("Direct retailer — no commission", "Kosherbyte Pesach Gifts", "Browse Passover gifts and confirm the specific Pesach certification before ordering.", "https://kosherbyte.com/Passover-Gifts_c_20.html"),
    ("Direct retailer — no commission", "Capalbo’s Kosher Gifts", "Shop the retailer’s specifically designated kosher selection, checking each individual item’s certification.", "https://www.capalbosonline.com/kosher/"),
    ("Direct retailer — no commission", "Kosher Values", "Browse packaged pantry foods, snacks, sauces and specialty groceries for delivery.", "https://koshervalues.com/"),
    ("Direct retailer — no commission", "All Kosher", "Explore fresh and frozen kosher food delivery; check location, certification and shipping conditions.", "https://allkosher.com/how-it-works/"),
]
kosher_affiliate_food = [
    mt_card("Marzipan Shabbat Shalom Placecards", "Edible Shabbos table gifts; the retailer lists cRc pareve certification. Contains almonds; check current labeling.", "products/marzipan-shabbat-shalom-placecards"),
    mt_card("Jewish Slang Marzipan Fortune Cookies", "A playful kosher food gift; retailer lists cRc certification and says not kosher for Pesach. Contains almonds; verify product packaging.", "products/jewish-slang-marzipan-fortune-cookies"),
]
kosher_content = '<section class="wrap charity-directory"><p class="charity-intro">Whether you are learning how to keep kosher or looking for everyday kosher foods, start with reliable kashrus guidance and check each product’s actual packaging.</p><p><a class="collection-link" href="/begin-keeping-kosher.html">New to Kashrus? How to Begin Keeping Kosher &rarr;</a></p><h2 class="observance-title">Learning How to Keep Kosher</h2>' + resource_grid(kosher_education) + '<h2 class="observance-title">Recognizing Kosher Symbols (Hechsherim)</h2><p class="charity-disclaimer">The official guides below display actual agency logos and explain the accompanying letters. Visit those guides to see the marks rather than relying on copied or recreated symbols. Check the exact product label, current certification and your own Rav’s standards. The appearance of a symbol on a website alone is not proof of certification.</p>' + resource_grid(kosher_symbols, "View official guides and symbols") + '<h2 class="observance-title">Kosher Food Gifts from Our Affiliate Retailer</h2>' + dept_disclosure + shop_dept_cards(kosher_affiliate_food) + '<h2 class="observance-title">Kosher Food &amp; Gift Delivery</h2><p class="charity-disclaimer">Order directly from these independent retailers. Bitachon Judaica does not currently receive commission or fulfill food orders for these listings. Verify the hechsher and any dairy, meat, Pesach or other special requirements for each product. Retailers control their shipping, refunds and availability.</p>' + resource_grid(kosher_food, "Visit retailer") + '<p><a class="collection-link" href="/shabbos-appliances.html">Shabbos Appliances &amp; Color-coded Kosher Kitchen &rarr;</a></p><p><a class="collection-link" href="/">Return to Bitachon Judaica &rarr;</a></p></section>'
page("keeping-kosher.html", "Keeping Kosher &amp; Kosher Food", hero("Kashrus in everyday life", "Keeping Kosher &amp; Kosher Food", "Learn the basics, recognize reliable certification marks and discover kosher food delivery.") + kosher_content)

# A community-maintained directory. Only official organization links are published after verification.
shul_directory = [
    ("Chicago, Illinois, USA", "Congregation K.I.N.S. of West Rogers Park", "2800 W. North Shore Ave., Chicago, IL 60645. Give through the congregation’s own donation form.", "https://www.congkins.org/form/donation"),
    ("Chicago, Illinois, USA", "Congregation Adas Yeshurun", "3050 W. Touhy Ave., Chicago, IL 60645. Choose the shul’s official donation and sponsorship options.", "https://www.adasyeshurun.com/donation"),
    ("Jerusalem, Israel", "Yeshurun Synagogue", "44 King George Street, Jerusalem. See official shul and charity-fund donation options.", "https://yeshurun.org.il/en/product-category/services/"),
    ("Thornhill, Ontario, Canada", "Beth Avraham Yoseph of Toronto (BAYT)", "613 Clark Avenue West, Thornhill, Ontario. Use the official visitor donation and payment page.", "https://www.bayt.ca/payment.php"),
    ("United Kingdom", "United Synagogue communities", "Use the network’s official giving page to select a participating synagogue or community.", "https://theus.org.uk/donate/"),
]
shul_form = r"""
<section class="wrap charity-directory" aria-labelledby="shul-suggest">
  <p class="charity-intro">From Chicago to Jerusalem and communities around the world, help us connect Jewish people with the shuls and synagogues they love.</p>
  <div class="charity-disclaimer">
    <strong>Support a shul directly.</strong> We do not accept, collect or process donations or receive a commission. The shul’s official donation page handles all contributions and receipts. Ask your Rav which gifts qualify for maaser, and check tax deductibility with the organization or your adviser.
  </div>
  <h2 id="shul-suggest" class="observance-title" style="text-align:center">Add Your Favorite Shul</h2>
  <p class="charity-intro">Suggest any shul, synagogue or kehilla anywhere in the world. We will verify public details before adding it to the directory.</p>
  <form class="form" id="shul-suggest-form" style="max-width:680px;text-align:left">
    <label for="shul_name">Shul / synagogue name *</label>
    <input id="shul_name" name="Shul name" type="text" required maxlength="160" placeholder="Congregation name">
    <label for="shul_city">City or town *</label>
    <input id="shul_city" name="City" type="text" required maxlength="100" placeholder="City">
    <label for="shul_region">State / province / region</label>
    <input id="shul_region" name="State or region" type="text" maxlength="100">
    <label for="shul_country">Country *</label>
    <input id="shul_country" name="Country" type="text" required maxlength="100" placeholder="Country">
    <label for="shul_address">Public shul address (optional)</label>
    <input id="shul_address" name="Public address" type="text" maxlength="220" placeholder="Street and postal code">
    <label for="shul_website">Official shul website (if known)</label>
    <input id="shul_website" name="Official website" type="url" maxlength="400" placeholder="https://">
    <label for="shul_donation">Official donation page (if known)</label>
    <input id="shul_donation" name="Official donation page" type="url" maxlength="400" placeholder="https://">
    <label for="shul_contact">Public shul office email or telephone (optional)</label>
    <input id="shul_contact" name="Public office contact" type="text" maxlength="200" placeholder="Only public organization contact details">
    <label for="shul_notes">Anything else we should know? (optional)</label>
    <textarea id="shul_notes" name="Notes" rows="4" maxlength="600" placeholder="For example, charity fund or learning sponsorship"></textarea>
    <p style="font-size:15px;line-height:1.5;color:#536175">Please do not enter bank, credit card, or personal financial details. The sender's email will be used only to review the suggestion, and will not be published.</p>
    <div class="center"><button type="submit">Prepare My Shul Suggestion</button></div>
    <p class="alt">This opens an email addressed to Bitachon Judaica. Review and send it using your email app. You can also copy the prepared suggestion below and email it to <a href="mailto:bitachonjudaica@gmail.com?subject=Shul%20directory%20suggestion%3A" style="color:#2B5C99">bitachonjudaica@gmail.com</a>.</p>
    <div id="shul-preview" hidden>
      <label for="shul-copy">Copy your prepared suggestion if your email app does not open</label>
      <textarea id="shul-copy" readonly rows="10"></textarea>
    </div>
  </form>
  <h2 class="observance-title">Explore Shuls &amp; Synagogues</h2>
  <p class="charity-intro">A growing starter directory of independent shuls. Select an official donation page to give directly.</p>
  """ + resource_grid(shul_directory, "Visit official donation page") + r"""
  <p><a class="collection-link" href="#shul-suggest">Suggest another shul &rarr;</a> &nbsp;·&nbsp; <a class="collection-link" href="/tzedakah.html">More Tzedakah organizations</a> &nbsp;·&nbsp; <a class="collection-link" href="/">Return home</a></p>
</section>
<script>
document.getElementById("shul-suggest-form").addEventListener("submit",function(e){
  e.preventDefault();
  var form=e.currentTarget, name=document.getElementById("shul_name").value.trim();
  var fields=Array.from(new FormData(form)).map(function(pair){return pair[0]+": "+String(pair[1]).trim();}).join("\n");
  var body="Please consider adding this shul to the Bitachon Judaica directory.\n\n"+fields;
  document.getElementById("shul-copy").value="Subject: Shul directory suggestion: "+name+"\n\n"+body;
  document.getElementById("shul-preview").hidden=false;
  location.href="mailto:bitachonjudaica@gmail.com?subject="+encodeURIComponent("Shul directory suggestion: "+name)+"&body="+encodeURIComponent(body);
});
</script>
"""
page("shul-directory.html", "Donate to Your Favorite Shul", hero("Connect our communities", "Donate to Your Favorite Shul", "Add your shul to a worldwide Jewish community giving directory.") + shul_form)

# Shabbos-friendly appliance research and separate, color-coded kitchen tools.
appliance_guides = [
    ("STAR-K certification", "Sabbath Mode Appliance Search", "Look up the exact appliance model number and certification before buying.", "https://www.star-k.org/appliance/"),
    ("STAR-K guidance", "Ovens, refrigerators and warming drawers", "Learn about certified Sabbath Mode and model-specific limitations.", "https://www.star-k.org/sabbath"),
    ("STAR-K guidance", "Sabbath Mode FAQs", "Understand the differences between Shabbos use and Yom Tov cooking; confirm your own Rav’s guidance.", "https://www.star-k.org/articles/articles/kosher-appliances/5290/sabbath-mode-faqs/"),
    ("Kashrus education", "Setting up a kosher kitchen — OK Kosher", "Learn about separate cookware, utensils and dishes; color coding is a helpful organizational custom.", "https://www.ok.org/consumers/your-kosher-kitchen/your-kosher-kitchen/"),
]
appliance_retail = [
    direct_card("Sabbath Mode Wall Ovens", "Compare single and double wall ovens; check the specific model against the STAR-K directory.", "https://www.ajmadison.com/buy/sabbath-mode-wall-ovens", "AJ Madison"),
    direct_card("Sabbath Mode Ranges", "Browse gas and electric ranges; certification and model features vary.", "https://www.ajmadison.com/buy/sabbath-mode-ranges", "AJ Madison"),
    direct_card("KitchenAid 30-inch Single Wall Oven", "Model KOES530SPS; retailer lists STAR-K certification. Independently check the current model listing.", "https://www.ajmadison.com/cgi-bin/ajmadison/KOES530SPS.html", "AJ Madison"),
    direct_card("Bosch 30-inch Slide-in Electric Range", "Model HEF1050MU; retailer lists STAR-K certification. Confirm the model, installation and certification before purchase.", "https://www.ajmadison.com/cgi-bin/ajmadison/HEF1050MU.html", "AJ Madison"),
    direct_card("Shop Major Appliances", "Explore kitchen appliances through the Illinois-based retailer; confirm model-specific Sabbath Mode before choosing.", "https://www.abt.com/", "Abt"),
]
shabbos_kitchen_products = [
    ("Shabbos Safe Warming Tray", "Manufacturer’s warming tray designed for permitted warming; check its instructions and ask your Rav about use.", "https://kosher-innovations.com/product/warming-tray/", "Kosher Innovations", False),
    ("Kosher Fridg-eez", "A refrigerator light-switch accessory; confirm compatibility with your appliance and prepare before Shabbos.", "https://kosher-innovations.com/product/fridg-eez/?wpam_id=8", "Kosher Innovations", True),
    ("Bug Checker MAX PRO", "An inspection light board for checking produce according to kashrus guidance.", "https://kosher-innovations.com/product/bug/?wpam_id=8", "Kosher Innovations", True),
    ("Shabbos Bottle Opener", "Designed for compatible North American plastic bottles; see the manufacturer’s instructions and your Rav’s guidance.", "https://kosher-innovations.com/product/bottle/", "Kosher Innovations", False),
]
color_cookware = [
    direct_card("7-Piece Kitchen Utensil Set", "Choose red for meat, blue for dairy or green for pareve. Includes common serving and cooking utensils.", "https://www.judaicaselections.com/products/kosher-kitchen-7-piece-utensil-set?variant=42784761348181", "Judaica Selections"),
    direct_card("Measuring Cups &amp; Spoons", "Choose separate color sets for meat, dairy and pareve baking or cooking.", "https://www.judaicaselections.com/products/kosher-kitchen-measuring-cup-spoon-set?variant=42784761151573", "Judaica Selections"),
    direct_card("Oven Mitt Set", "Red, blue and green options to help keep kitchen equipment separate.", "https://www.judaicaselections.com/products/kosher-kitchen-oven-mitt-set?variant=42784761446485", "Judaica Selections"),
    direct_card("Kosher Kitchen Labels", "Mark dedicated pots, pans and containers with red, blue and green labels suitable for the intended use.", "https://www.judaicaselections.com/products/kosher-kitchen-labels-24-pack?variant=42784762396757", "Judaica Selections"),
    direct_card("Color-coded Aluminum Sheet Pan", "Select the red, blue or green option; see current availability and care instructions.", "https://www.thekoshercook.com/products/aluminum-sheet-pan-medium-13-x18", "The Kosher Cook"),
    direct_card("Flexible Cutting Board", "Choose red, blue and green for separate preparation areas; see current availability.", "https://www.thekoshercook.com/products/flex-cutting-board-small", "The Kosher Cook"),
    direct_card("Color-coded Peelers", "Choose your designated kitchen color, including red, blue and green.", "https://www.thekoshercook.com/products/peelers", "The Kosher Cook"),
    direct_card("Kosher Kitchen Can Opener", "Select the handle color for each set of dedicated utensils.", "https://www.thekoshercook.com/products/can-opener", "The Kosher Cook"),
]
appliance_page = '<section class="wrap charity-directory"><p class="charity-intro">From a practical kitchen tool to a full new oven, find Shabbos-friendly appliance resources and cookware for an organized kosher home.</p><p class="charity-disclaimer"><strong>Important:</strong> A Sabbath Mode setting does not permit cooking on Shabbos. Model-specific certification, manufacturer directions and the halachic distinctions for Shabbos versus Yom Tov matter. Ask your Rav and check the current certifier listing before buying or using an appliance.</p><h2 class="observance-title">Sabbath Mode &amp; Kosher Kitchen Guidance</h2>' + resource_grid(appliance_guides) + '<h2 class="observance-title">Ovens, Ranges &amp; Major Appliances</h2>' + dept_disclosure + shop_dept_cards(appliance_retail) + '<h2 class="observance-title">Shabbos &amp; Kosher Kitchen Helpers</h2>' + shop_dept_cards(shabbos_kitchen_products) + '<h2 class="observance-title">Color-coded Cookware &amp; Kitchen Tools</h2><div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;max-width:750px;margin:20px auto"><div style="border:1px solid #ad322e;background:#fdf0ef;color:#8f2624;border-radius:8px;padding:14px 4px;font-size:18px;font-weight:600">RED<br>Fleishig<br><small>Meat</small></div><div style="border:1px solid #2B5C99;background:#eef4fb;color:#203F69;border-radius:8px;padding:14px 4px;font-size:18px;font-weight:600">BLUE<br>Milchig<br><small>Dairy</small></div><div style="border:1px solid #39794d;background:#eff7ee;color:#235732;border-radius:8px;padding:14px 4px;font-size:18px;font-weight:600">GREEN<br>Pareve<br><small>Neutral</small></div></div><p class="charity-intro">Use separate, clearly designated sets; color coding is an organizational aid, not a substitute for kosher preparation or kashering.</p>' + shop_dept_cards(color_cookware) + '<p><a class="collection-link" href="/keeping-kosher.html">More Keeping Kosher resources &rarr;</a> &nbsp;·&nbsp; <a class="collection-link" href="/">Return home</a></p></section>'
page("shabbos-appliances.html", "Shabbos Appliances &amp; Kosher Kitchen", hero("A thoughtful Jewish kitchen", "Shabbos Appliances &amp; Kosher Kitchen", "Explore oven and appliance guides, warming tools, and red, blue and green kitchenware.") + appliance_page)

# Warm, noncommercial introductory learning guides. A Rav guides the details and full observance.
begin_kosher_resources = [
    ("Start here", "Can I Go Kosher at My Own Pace?", "A compassionate explanation of making the transition while learning what full kosher observance requires.", "https://www.chabad.org/library/article_cdo/aid/1184892/jewish/Can-I-Go-Kosher-at-My-Own-Pace.htm"),
    ("Kosher basics", "What Is Kosher? — OU Kosher", "Learn about kosher ingredients, permitted foods and separating meat and dairy.", "https://oukosher.org/what-is-kosher/"),
    ("Kosher symbols", "cRc Acceptable Kashrus Agencies", "Look at the current official certification symbols and the Chicago Rabbinical Council’s recommendations.", "https://consumer.crckosher.org/acceptable-kashrus-agencies/"),
    ("Kitchen preparation", "Koshering Your Kitchen — Chabad", "A guide to planning the transition and arranging separate kitchen equipment.", "https://www.chabad.org/library/article_cdo/aid/82667/jewish/The-Kosher-Kitchen.htm"),
    ("Kosher kitchen advice", "cRc Kashering Guidance", "Learn which processes need guidance from your Rav before using previously non-kosher cookware.", "https://consumer.crckosher.org/consumer/kashering/"),
    ("Food and products", "OU Kosher Product Search", "Check current kosher certification for specific products.", "https://oukosher.org/product-search/"),
]
begin_shabbos_resources = [
    ("The meaning of Shabbos", "What Is Shabbat? — Chabad", "Read an introduction to the day of rest and its meaning and basic observance.", "https://www.chabad.org/library/article_cdo/aid/633659/jewish/Shabbat-What-Is-It.htm"),
    ("Weekly preparation", "Shabbat A to Z", "Walk through preparation, the meals, observance, and ending Shabbos.", "https://www.chabad.org/library/article_cdo/aid/257569/jewish/Shabbat-A-to-Z.htm"),
    ("Shabbos times", "MyZmanim", "Enter your ZIP code or city to find the local times for candle lighting and the end of Shabbos. Follow your community’s minhag.", "https://www.myzmanim.com/search.aspx?lang=en"),
    ("Candle lighting", "How to Light Shabbat Candles", "Learn the blessings and preparation according to the relevant minhag.", "https://www.chabad.org/library/article_cdo/aid/110394/jewish/How.htm"),
    ("Kiddush and meals", "A Short Guide to Shabbat Evening", "Learn about prayer, Kiddush, challah and the Friday night meal.", "https://www.chabad.org/library/article_cdo/aid/253218/jewish/A-Short-Guide-to-Shabbat-Evening.htm"),
    ("Ending Shabbos", "Havdalah", "Learn the ceremony that marks the transition back to the weekday after Shabbos ends.", "https://www.chabad.org/library/article_cdo/aid/607594/jewish/Havdalah.htm"),
]
begin_kosher = """
<section class="wrap charity-directory">
  <p class="charity-intro">Welcome! If keeping kosher is new to you, you can begin learning today. You do not have to figure it out alone.</p>
  <div class="charity-disclaimer" style="text-align:left;max-width:880px">
    <h2 style="color:#203F69;font:600 23px/1.4 Jost,Arial,sans-serif;margin:0 0 10px">Where to Begin</h2>
    <ol style="padding-left:24px;margin:0;font-size:17px;line-height:1.7">
      <li><strong>Speak with a Rav.</strong> Ask a trusted Orthodox rabbi to help you understand the halachos and plan how to make your kitchen kosher.</li>
      <li><strong>Learn to read food labels.</strong> Look for a reliable hechsher on the exact product package and check any questions with the certifying agency or your Rav.</li>
      <li><strong>Separate meat and dairy.</strong> Designate separate dishes, cutlery, pots, pans and preparation tools. Color coding can make this easier: red for meat, blue for dairy and green for pareve.</li>
      <li><strong>Prepare your kitchen with guidance.</strong> Some previously used equipment may need kashering or replacement. Ask before using it for kosher food.</li>
    </ol>
    <p style="margin:12px 0 0">These are starting points for learning, not a complete halachic checklist or a substitute for rabbinic guidance.</p>
  </div>
  <h2 class="observance-title">Trusted Resources for Your Next Steps</h2>
  """ + resource_grid(begin_kosher_resources) + """
  <p><a class="collection-link" href="/jewish-listening.html#food-brachos">Listen and learn food brachos &rarr;</a> &nbsp; <a class="collection-link" href="/jewish-flash-cards.html#brachos">Practice with flash cards &rarr;</a></p>
  <p><a class="collection-link" href="/keeping-kosher.html">Explore kosher food and certification symbols &rarr;</a></p>
  <p><a class="collection-link" href="/shabbos-appliances.html">Explore color-coded kitchen tools &rarr;</a></p>
  <p><a class="collection-link" href="/#discover-jewishness">Return to Discover Your Jewishness &rarr;</a></p>
</section>
"""
page("begin-keeping-kosher.html", "How to Begin Keeping Kosher", hero("Keeping Kosher Made Simple", "How to Begin Keeping Kosher", "Practical first steps and trusted kashrus resources.") + begin_kosher)

begin_shabbos = """
<section class="wrap charity-directory">
  <p class="charity-intro">Shabbos is a weekly gift of holiness, rest, prayer, family and Torah. If you are beginning to learn about keeping Shabbos, we're glad you're here.</p>
  <div class="charity-disclaimer" style="text-align:left;max-width:880px">
    <h2 style="color:#203F69;font:600 23px/1.4 Jost,Arial,sans-serif;margin:0 0 10px">Where to Begin</h2>
    <ol style="padding-left:24px;margin:0;font-size:17px;line-height:1.7">
      <li><strong>Learn the meaning and laws with a Rav.</strong> Ask a trusted Orthodox rabbi about the 39 categories of prohibited work and how to observe Shabbos fully.</li>
      <li><strong>Prepare before Friday evening.</strong> Check your local Shabbos times, arrange kosher meals, challah, wine or grape juice, candles and household needs in advance.</li>
      <li><strong>Welcome Shabbos.</strong> Light candles at the appropriate local time before Shabbos, following your minhag. Learn Kiddush and enjoy the Shabbos meals with family or community.</li>
      <li><strong>Make space for holiness.</strong> Learn Torah, pray, rest, and spend time with loved ones. Refrain from prohibited work throughout Shabbos, including ordinary cooking, business and using electronics.</li>
      <li><strong>End Shabbos with Havdalah.</strong> Check the local end time and learn the blessings and customs with your Rav.</li>
    </ol>
    <p style="margin:12px 0 0">These are introductory learning steps, not a complete guide to the halachos of Shabbos. Every detail matters; ask a Rav as you learn.</p>
  </div>
  <h2 class="observance-title">Trusted Resources for Your Next Steps</h2>
  """ + resource_grid(begin_shabbos_resources) + """
  <p><a class="collection-link" href="/jewish-listening.html#important-prayers">Hear important prayers &rarr;</a> &nbsp; <a class="collection-link" href="/jewish-flash-cards.html#shabbos-kosher">Practice with flash cards &rarr;</a></p>
  <p><a class="collection-link" href="/tefillah-torah.html">Explore prayer and Torah learning &rarr;</a></p>
  <p><a class="collection-link" href="/shabbos.html">Explore Shabbos and Yom Tov essentials &rarr;</a></p>
  <p><a class="collection-link" href="/#discover-jewishness">Return to Discover Your Jewishness &rarr;</a></p>
</section>
"""
page("begin-keeping-shabbos.html", "How to Begin Keeping Shabbos", hero("Keeping Shabbos Made Simple", "How to Begin Keeping Shabbos", "Practical preparation, learning and community resources.") + begin_shabbos)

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
    ("tallis-tefillin", "Tallis &amp; Tefillin"),
    ("shabbos", "Shabbos &amp; Yom Tov"),
    ("holidays", "Jewish Holidays &amp; Observances"),
    ("mezuzahs", "Handmade Jewish Items &amp; Mezuzahs"),
    ("jewelry", "Jewelry"),
    ("art", "Jewish Art"),
    ("home", "Home Décor"),
    ("clothing", "Clothing &amp; Accessories"),
    ("sheitels", "Sheitels &amp; Wigs"),
    ("baby", "Maternity, Nursing &amp; Baby"),
    ("children", "Children's Gifts"),
    ("learning", "Jewish Learning &amp; Education"),
    ("flash-cards", "Buy Jewish Flash Cards"),
    ("schools", "Jewish Schools &amp; Teachers"),
    ("music", "Jewish Music"),
    ("personalized", "Personalized Gifts &amp; Custom Keepsakes"),
    ("simchas", "Weddings &amp; Simchas"),
    ("under25", "Gifts Under $25"),
    ("luxury", "Luxury Gifts"),
    ("unique-gifts", "Unique Gifts for the Person Who Has Everything"),
    ("tzedakah", "Tzedakah &amp; Maaser"),
    ("tefillah-torah", "Tefillah &amp; Torah Learning"),
    ("keeping-kosher", "Keeping Kosher &amp; Kosher Food"),
    ("shul-directory", "Donate to Your Favorite Shul"),
    ("shabbos-appliances", "Shabbos Appliances &amp; Kosher Kitchen"),
]
shopping_links = ""
shopping_picture_links = ""
for index, (key, label) in enumerate(shopping_groups):
    href = {"personalized": "/personalized-gifts.html", "unique-gifts": "/unique-gifts.html", "baby": "/maternity-baby.html", "mezuzahs": "/handmade.html", "books": "/books.html", "shabbos": "/shabbos.html", "tzedakah": "/tzedakah.html", "holidays": "/holidays.html", "tallis-tefillin": "/tallis-tefillin.html", "learning": "/jewish-learning.html", "flash-cards": "/shop-flash-cards.html", "schools": "/jewish-schools.html", "sheitels": "/sheitels.html", "music": "/jewish-music.html", "tefillah-torah": "/tefillah-torah.html", "keeping-kosher": "/keeping-kosher.html", "shul-directory": "/shul-directory.html", "shabbos-appliances": "/shabbos-appliances.html"}.get(key, f"/browse.html?group={key}")
    shopping_links += f'<a href="{href}" data-group="{key}">{label}</a>'
    original_keys = [k for k, _ in shopping_groups if k not in ("sheitels", "flash-cards", "schools", "unique-gifts")]
    original_index = original_keys.index(key) if key in original_keys else 0
    sheet = original_index // 9 + 1
    tile = original_index % 9
    x, y = (tile % 3) * 50, (tile // 3) * 50
    if key == "unique-gifts":
        picture = '<span class="category-picture" aria-hidden="true" style="background-image:url(/assets/category-unique-gifts.svg);background-size:cover;background-position:center"></span>'
    elif key == "sheitels":
        picture = '<span class="category-picture" aria-hidden="true" style="background-image:url(/assets/category-sheitels.svg);background-size:cover;background-position:center"></span>'
    elif key == "flash-cards":
        picture = '<span class="category-picture" aria-hidden="true" style="background-image:url(/assets/category-flash-cards.svg);background-size:cover;background-position:center"></span>'
    elif key == "schools":
        picture = '<span class="category-picture" aria-hidden="true" style="background-image:url(/assets/category-schools.svg);background-size:cover;background-position:center"></span>'
    elif key in ("tefillah-torah", "keeping-kosher", "shul-directory", "shabbos-appliances"):
        picture = f'<span class="category-picture" aria-hidden="true" style="background-image:url(/assets/category-{key}.webp);background-size:cover;background-position:center"></span>'
    else:
        picture = f'<span class="category-picture" aria-hidden="true" style="background-image:url(/assets/category-sheet-{sheet}.webp);background-position:{x}% {y}%"></span>'
    shopping_picture_links += f'<a href="{href}" data-group="{key}">{picture}<span class="category-label">{label}</span></a>'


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

for h in holiday_collections:
    cards = ''.join(f'<article class="holiday-item"><h2>{label}</h2><p>{desc}</p><a href="{moderntribe_link("products/"+slug)}" target="_blank" rel="sponsored nofollow external noopener">See price &amp; availability &rarr;</a><small>Sold by ModernTribe</small></article>' for label, slug, desc in h["items"])
    full_collection = f'<a class="holiday-all" href="{moderntribe_link("collections/"+h["collection"])}" target="_blank" rel="sponsored nofollow external noopener">Browse all {h["title"]} products at ModernTribe &rarr;</a>'
    extra = ''
    if h["slug"] == "shabbos":
        extra = '<div class="holiday-grid"><article class="holiday-item"><h2>KosherLamp® 360</h2><p>Compact Shabbos lamp with color options.</p><a href="https://kosher-innovations.com/kosherlamp360/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">See price &amp; availability &rarr;</a><small>Sold by Kosher Innovations</small></article><article class="holiday-item"><h2>Shabbos Toothbrush</h2><p>See the manufacturer’s product details and options.</p><a href="https://kosher-innovations.com/toothbrush/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">See price &amp; availability &rarr;</a><small>Sold by Kosher Innovations</small></article></div>'
    page(h["slug"]+".html", h["title"], hero("Holiday shopping", h["title"], h["sub"]) + '<section class="wrap holiday-shop"><p class="holiday-disclosure">These are affiliate recommendations. Bitachon Judaica may earn a commission on qualifying purchases. The retailer provides current prices, checkout, shipping and returns. Please confirm availability and suitability with the retailer before ordering.</p>' + full_collection + '<div class="holiday-grid">' + cards + '</div>' + extra + '<a class="holiday-all" href="/shop.html">Continue shopping at Bitachon Judaica &rarr;</a></section>')


# More holiday collections from the same approved affiliate partner.
extra_holidays = [
    ("rosh-hashanah", "Rosh Hashanah", "Honey dishes, apple-themed gifts and tableware", "rosh-hashanah"),
    ("chanukah", "Chanukah", "Menorahs, dreidels and gifts", "hanukkah"),
    ("tu-bshevat", "Tu B'Shevat", "Tree of life and nature-inspired Jewish gifts", "tu-bshevat"),
    ("shavuos", "Shavuos", "Holiday table decorations and gifts", "shavuot"),
    ("tu-bav", "Tu B'Av", "Thoughtful gifts for loved ones", "love-gifts"),
]
calendar_resources = [
    ("Yom Kippur", "The Day of Atonement"),
    ("Shemini Atzeres", "A day of assembly and prayer"),
    ("Simchas Torah", "Celebrate the Torah"),
    ("Hoshanah Rabbah", "The final day of Sukkos"),
    ("Lag BaOmer", "A special day during Sefiras HaOmer"),
    ("Pesach Sheni", "Second Passover"),
    ("Sefiras HaOmer", "Counting the Omer"),
    ("Rosh Chodesh", "The new Jewish month"),
    ("Elul", "Preparation for the High Holidays"),
    ("Ta'anis Esther", "Fast of Esther before Purim"),
    ("Shushan Purim", "Purim in walled cities"),
    ("Shivah Asar B'Tammuz", "Fast of the 17th of Tammuz"),
    ("The Three Weeks &amp; Tisha B'Av", "Days of mourning and remembrance"),
    ("Tzom Gedaliah", "Fast of Gedaliah"),
    ("Asarah B'Teves", "Fast of the tenth of Teves"),
]
calendar_url = "https://www.chabad.org/holidays/default_cdo/jewish/holidays.htm"
def resource_cards():
    return ''.join(f'<article class="season-card resource-card"><strong>{name}</strong><span>{desc}</span><a class="season-action" href="{calendar_url}" target="_blank" rel="external noopener">Jewish holiday information &rarr;</a></article>' for name,desc in calendar_resources)

all_holiday_shopping = holiday_home_links() + '<div class="season-links extra-season-links">' + ''.join(
    f'<a class="season-card" href="{moderntribe_link("collections/"+collection)}" target="_blank" rel="sponsored nofollow external noopener"><strong>{title}</strong><span>{sub}</span><span class="season-action">Explore at ModernTribe &rarr;</span></a>'
    for _,title,sub,collection in extra_holidays
) + '</div>'
page("holidays.html", "Jewish Holidays", hero("The Jewish calendar", "Jewish Holidays &amp; Observances", "Explore Shabbos and Yom Tov throughout the year.") + '<section class="wrap holiday-shop"><p class="holiday-disclosure">Shop through our affiliate partner ModernTribe, or explore the Jewish calendar and resources below. We may earn a commission on qualifying affiliate purchases. Educational and charitable links are not affiliate links.</p>' + all_holiday_shopping + '<h2 class="observance-title">Other Holidays &amp; Observances</h2><div class="season-links">' + resource_cards() + '</div><p><a class="holiday-all" href="https://www.myzmanim.com/search.aspx?lang=en" target="_blank" rel="external noopener">Find local Shabbos &amp; Yom Tov times &rarr;</a></p><p><a class="collection-link" href="/tzedakah.html">Tzedakah &amp; Maaser</a> · <a class="collection-link" href="/shop.html">Return to shopping</a></p></section>')
# A paginated cross-retailer gift catalog, drawn from verified purchase destinations.
# No product images are copied; the existing authorized Kosher Innovations photos stay on the homepage.
home_featured_gifts = [
    mt_card("Jewish Foods Kitchen Towel", "A cheerful gift for the kitchen or a Shabbos host.", "products/jewish-foods-kitchen-towel"),
    mt_card("Sterling Silver Star of David Necklace", "A meaningful piece for a bar or bas mitzvah, birthday or simcha.", "products/unisex-star-of-david-necklace-sterling-silver"),
    direct_card("Alef-Beis Classroom Poster", "A colorful introductory Hebrew letter chart.", "https://www.tjssc.com/hebrew-aleph-bet-ot-potachat-poster/", "Benny's Educational Toys"),
    mt_card("Personalized Hearts Mezuzah Case", "A name-personalized gift for a child's room. Confirm scroll requirements separately.", "products/customizable-hearts-mezuzah-choose-name-and-color"),
    mt_card("Woman of Valor Candlesticks", "An elegant gift for a Shabbos or simcha table.", "products/women-of-valor-candleholders-gold"),
    direct_card("The Music of Shabbos – Double Album", "Purchase the licensed album directly from the music retailer.", "https://mostlyshop.com/products/the-music-of-shabbos-the-double-album", "Mostly Music"),
    mt_card("Magnetic Hebrew Alphabet Kit", "Letters and pronunciation practice for children or adults.", "products/magnetic_hebrew_alphabet_kit"),
    mt_card("Jewish Holiday Activity Book", "Interactive holiday learning for little hands.", "products/jewish-holiday-book"),
    direct_card("Heartwood Mahogany Mezuzah Case", "A wood case for the home. Confirm the correct kosher scroll separately.", "https://mezuzahstore.com/products/heartwood-mahogany-wood-mezuzah-case", "Mezuzah Store"),
    mt_card("Blue Marble Challah Board", "A decorative gift for the Shabbos table.", "products/blue-marble-glass-challah-board"),
    mt_card("Personalized Hebrew Name Puzzle", "A child's name in Hebrew or English letters.", "products/personalized_hebrew_name_puzzle"),
    direct_card("Journey to the Land of Anger", "A children's story teaching middos and derech eretz.", "https://menuchapublishers.com/products/journey-to-the-land-of-anger", "Menucha Publishers"),
    mt_card("Soft Shabbos Play Set", "Pretend-play Shabbos for ages three and up.", "products/soft-shabbat-play-set-ages-3"),
    mt_card("Star of David Serving Platter", "An attractive serving piece for host gifts.", "products/spode-oval-star-of-david-platter"),
    direct_card("24Six Solo SELECT Player", "A dedicated device for Jewish music and stories.", "https://shop.24six.app/products/24six-solo-select", "24Six"),
    mt_card("Personalized Alef-Beis Print", "Hebrew alphabet wall art with personalization options.", "products/personalized-alef-bet-colorful"),
    mt_card("Blue Woven Striped Tallit", "A tallis with matching bag and kippah; check suitability.", "products/blue-embroidered-tallit-with-atara-and-woven-stripes"),
    direct_card("Large Alef-Beis Flash Cards", "Hebrew learning cards with a vowel wheel.", "https://www.tjssc.com/large-aleph-bet-flash-cards-letters-with-vowel-wheel/", "Benny's Educational Toys"),
    mt_card("Blue Hamsa Serving Set", "A serving dish for entertaining and gifts.", "products/bohemian-blue-hamsa-dipping-and-serving-set"),
    mt_card("It's a Mitzvah! Board Book", "Introduce young children to kindness and good deeds.", "products/its-a-mitzvah-board-book"),
    mt_card("Hand-Painted Shabbos Candles", "A colorful gift of four candles.", "products/hand-painted-sunset-shabbat-candles-pack-of-4"),
    direct_card("The Steinsaltz Chumash", "Hebrew and English Torah commentary.", "https://korenpub.com/collections/hebrew-english-humash/products/the-steinsaltz-humash-2nd-editionhardcoverlarge", "Koren Publishers"),
    mt_card("Choshen Tallit", "A premium artisan prayer shawl.", "products/choshen-tallit"),
    mt_card("Watercolor Pomegranate Tallit", "A premium artistic design with decorative beading.", "products/watercolor-pomegranate-with-seafoam-beading-tallit"),
]
catalog_extra = [
    ("KosherLamp 360", "Compact Shabbos lamp for home and travel.", "https://kosher-innovations.com/kosherlamp360/?wpam_id=8", "Kosher Innovations", True),
    ("Shabbos Toothbrush", "A practical separate toothbrush for Shabbos; contains latex.", "https://kosher-innovations.com/toothbrush/?wpam_id=8", "Kosher Innovations", True),
]
for h in holiday_collections:
    for title, slug, desc in h["items"]:
        if slug not in ("etrog-lulav-set","etrog-lulav-set-from-israel"):
            catalog_extra.append(mt_card(title,desc,"products/"+slug))
for group in (tallis_items,tefillin_items,music_items,education_letters,education_middos,education_posters,education_play,education_torah):
    catalog_extra.extend(x for x in group if "/products/" in x[2])
catalog_extra += [mt_card(title,"Explore the book and its current edition.",path) for title,path in book_options if path.startswith("products/")]
# Scalable, verified text-only links with the existing affiliate ID. Use authorized images only.
feed_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "affiliate-text-catalog.json")
if os.path.isfile(feed_path):
    with open(feed_path, encoding="utf-8") as f:
        feed = json.load(f)
    for row in feed.get("items", []):
        path = row.get("path","")
        if not re.fullmatch(r"products/[A-Za-z0-9_-]+", path):
            continue
        title = html.escape(row["title"],quote=False)
        category = html.escape(row["category"],quote=False)
        catalog_extra.append(mt_card(title, category + ". See options at the retailer.", path))

all_gift_items = list(dict((item[2],item) for item in reversed(home_featured_gifts + catalog_extra)).values())[::-1]
# Preserve the curated homepage ordering and add remaining individual products, without duplicates.
all_gift_items = list(dict((item[2],item) for item in home_featured_gifts).values()) + [item for item in all_gift_items if item[2] not in {i[2] for i in home_featured_gifts}]
with open(os.path.join(OUT, "assets", "gift-search-index.json"), "w", encoding="utf-8") as f:
    json.dump([{"title":html.unescape(title),"description":html.unescape(desc),"url":url,"seller":html.unescape(seller),"affiliate":aff} for title,desc,url,seller,aff in all_gift_items],f,ensure_ascii=False,separators=(",",":"))
gift_search_box = '<form class="gift-search-form" action="/gifts.html" method="get" role="search" aria-label="Search all gifts"><label for="gift-search-box">Find exactly what you’re looking for</label><div><input id="gift-search-box" name="q" type="search" required maxlength="100" placeholder="Try mezuzah, jewelry, challah, gifts…"><button type="submit">Search Gifts</button></div></form><div id="gift-search-results" hidden><p id="gift-search-status" aria-live="polite"></p><div class="holiday-grid" id="gift-search-grid"></div><button class="holiday-all" id="gift-search-more" type="button" hidden>Show more results</button><p><a class="collection-link" href="/gifts.html">Clear search and browse all gifts &rarr;</a></p></div><script src="/assets/gift-search.js?v=3" defer></script>'
GIFT_PAGE_SIZE = 16
def gift_path(n):
    return "/gifts.html" if n==1 else f"/gifts-{n}.html"
gift_pages = (len(all_gift_items)+GIFT_PAGE_SIZE-1)//GIFT_PAGE_SIZE
def gift_page_nav(current):
    def link(n,label):
        current_attr = ' aria-current="page"' if n==current else ''
        return f'<a href="{gift_path(n)}"{current_attr}>{label}</a>'
    previous=link(current-1,"&larr; Previous") if current>1 else ""
    following=link(current+1,"Next &rarr;") if current<gift_pages else ""
    display = list(range(1,gift_pages+1)) if gift_pages <= 9 else sorted({1, gift_pages, *range(max(1,current-3),min(gift_pages,current+3)+1)})
    numbers = []
    for n in display:
        if numbers and n>last+1:
            numbers.append('<span class="gift-pagination-gap" aria-hidden="true">…</span>')
        numbers.append(link(n,str(n)))
        last=n
    return '<nav class="gift-pagination" aria-label="Gift catalog pages">'+previous+''.join(numbers)+following+'</nav>'
# Original illustrative gift-type pictures, not photographs of specific retailer inventory.
def gift_example_cards(items):
    cards = []
    for index, (title, desc, url, seller, aff) in enumerate(items):
        rel = "sponsored nofollow external noopener" if aff else "external noopener"
        x = (index % 4) * 100 / 3
        y = (index // 4) * 100 / 3
        cards.append(f'<article class="holiday-item gift-example-card"><a class="gift-example-link" href="{url}" target="_blank" rel="{rel}" aria-label="View exact retailer item: {html.escape(html.unescape(title),quote=True)}"><span class="gift-example-image" style="background-position:{x:.4f}% {y:.4f}%" aria-hidden="true"></span><span class="gift-example-caption">Gift-type illustration · not actual product photo</span></a><h2>{title}</h2><p>{desc}</p><a href="{url}" target="_blank" rel="{rel}">View actual product &amp; price &rarr;</a><small>{seller} · {"Affiliate link" if aff else "Direct retailer link (no commission)"}</small></article>')
    return '<div class="holiday-grid">' + "".join(cards) + '</div>'

def gift_catalog_slice(n):
    begin=(n-1)*GIFT_PAGE_SIZE
    items = all_gift_items[begin:begin+GIFT_PAGE_SIZE]
    note = '<p class="gift-example-disclaimer">Illustrative gift-type pictures below are for inspiration; they are not the retailer’s actual product photos. Click to see the exact product, options and current price.</p>' if n == 1 else ""
    cards = gift_example_cards(items) if n == 1 and items == home_featured_gifts[:GIFT_PAGE_SIZE] else shop_dept_cards(items)
    return '<p class="gift-catalog-count">Showing '+str(begin+1)+'–'+str(min(begin+GIFT_PAGE_SIZE,len(all_gift_items)))+' of '+str(len(all_gift_items))+' items</p>'+note+cards+gift_page_nav(n)
gift_catalog_disclosure = '<p class="holiday-disclosure">Browse individual items from a growing selection of retailers. Each link opens the exact item page in a new tab for purchase, current pricing and availability. Bitachon Judaica may earn a commission through affiliate links; other retailer links are provided for convenience.</p>'
for n in range(1,gift_pages+1):
    page(gift_path(n)[1:],f"Jewish Gifts – Page {n}",hero("Discover Jewish Gifts","Jewish Gift Catalog","Gifts for every occasion, interest and budget.")+'<section class="wrap holiday-shop gift-catalog">'+gift_search_box+gift_catalog_disclosure+'<div id="gift-catalog-default">'+gift_catalog_slice(n)+'</div><p><a class="collection-link" href="/">Return to Bitachon Judaica home</a></p></section>')
home_gift_catalog = '<section class="gift-catalog home-gift-catalog" aria-label="Individual gifts and catalog pages"><h3>Find Something Special</h3>'+gift_catalog_disclosure+gift_catalog_slice(1)+'</section>'


# The full calendar is reached through the single holiday category box.

home = """
<div class="home-hero">
  <div class="wrap">
    <aside aria-label="Our commitment to maaser and tzedakah" style="max-width:950px;margin:16px auto 8px;padding:12px 14px;text-align:center;border-top:1px solid #d9c79b;border-bottom:1px solid #d9c79b;color:#203F69;background:#faf7ef;font:400 17px/1.5 Jost,Arial,sans-serif">
      <strong style="font-weight:600">Maaser Kesafim (<span lang="he" dir="rtl">מעשר כספים</span>) &amp; Tzedakah (<span lang="he" dir="rtl">צדקה</span>)</strong><br>
      Guided by Torah, our intention, bli neder, is to give 10% of our own net profits to Jewish charitable causes.
      <span style="display:block;font-size:15px;margin-top:4px"><a href="/tzedakah.html" style="color:#2B5C99;text-decoration:underline;text-underline-offset:3px">Explore our Tzedakah directory</a> &nbsp;·&nbsp; <a href="/contact.html" style="color:#2B5C99;text-decoration:underline;text-underline-offset:3px">Suggest a Jewish charity to add</a></span>
    </aside>
    <p style="text-align:center;color:#2B5C99;font-size:20px;line-height:1.5;margin:12px 0">Welcome to Bitachon Judaica!</p>
    <p class="home-kicker">Mezuzah covers, gifts, apparel, and Jewish art.</p>
    <section class="front-gift-finds" aria-labelledby="front-finds-title">
      <span class="front-finds-eyebrow">Thoughtful finds for every occasion</span>
      <h2 id="front-finds-title">Discover Something Special</h2>
      <div class="front-finds-grid">
        <a class="front-find-card" href="https://kosher-innovations.com/kosherlamp360/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">
          <div class="front-find-photo actual"><img src="https://kosher-innovations.com/wp-content/uploads/2024/01/360_pink-150x150.jpg" alt="Pink KosherLamp 360" width="150" height="150" decoding="async"></div>
          <span class="front-find-name">KosherLamp&reg; 360</span><span class="front-find-cta">See product &rarr;</span>
        </a>
        <a class="front-find-card" href="/browse.html?group=jewelry">
          <div class="front-find-photo inspiration" style="background-position:0% center" role="img" aria-label="Illustration of a gold Star of David necklace"></div>
          <span class="front-find-name">Jewelry &amp; Treasures</span><span class="front-find-cta">Explore collection &rarr;</span>
        </a>
        <a class="front-find-card" href="/purim.html">
          <div class="front-find-photo inspiration" style="background-position:50% center" role="img" aria-label="Illustrative Purim gift basket"></div>
          <span class="front-find-name">Purim Gift Ideas</span><span class="front-find-cta">Explore collection &rarr;</span>
        </a>
        <a class="front-find-card" href="/passover.html">
          <div class="front-find-photo inspiration" style="background-position:100% center" role="img" aria-label="Illustrative Pesach seder table gift"></div>
          <span class="front-find-name">Pesach Essentials</span><span class="front-find-cta">Explore collection &rarr;</span>
        </a>
        <a class="front-find-card" href="https://kosher-innovations.com/toothbrush/?wpam_id=8" target="_blank" rel="sponsored nofollow external noopener">
          <div class="front-find-photo actual"><img src="https://kosher-innovations.com/wp-content/uploads/2023/06/Toothbrush_2-150x150.png" alt="Kosher Innovations Shabbos toothbrushes" width="150" height="150" decoding="async"></div>
          <span class="front-find-name">Shabbos Toothbrushes</span><span class="front-find-cta">See product &rarr;</span>
        </a>
      </div>
      <p class="front-finds-note">Collection photos are illustrative gift ideas. Lamp and toothbrush photos show products from Kosher Innovations; we may earn a commission on qualifying purchases. Outside stores may display imagery that does not meet your personal shmiras einayim standards.</p>
    </section>
    <section class="jewishness-directory" id="discover-jewishness" aria-labelledby="jewishness-title">
      <h2 id="jewishness-title">Discover Your Jewishness</h2>
      <p>Explore, learn, celebrate and connect. Choose a link to go straight to the part of our Jewish destination that interests you.</p>
      <div class="listen-spotlight" aria-labelledby="listen-spotlight-title">
        <h3 id="listen-spotlight-title">Listen, Learn &amp; Practice</h3>
        <div class="listen-shortcuts">
          <a href="/jewish-listening.html#spoken-hebrew"><span class="listen-mark" aria-hidden="true">▶</span><strong>Learn to Speak Hebrew</strong><span>Conversational Hebrew audio</span><span class="listen-action">Listen &amp; learn &rarr;</span></a>
          <a href="/jewish-listening.html#food-brachos"><span class="listen-mark" aria-hidden="true">▶</span><strong>Learn Brachos for Food</strong><span>Hear blessings before and after eating</span><span class="listen-action">Listen &amp; learn &rarr;</span></a>
          <a href="/jewish-listening.html#important-prayers"><span class="listen-mark" aria-hidden="true">▶</span><strong>Learn Hebrew Prayers</strong><span>Shema, Modeh Ani, Tehillim and more</span><span class="listen-action">Listen &amp; learn &rarr;</span></a>
          <a href="/jewish-flash-cards.html"><span class="listen-mark" aria-hidden="true">א</span><strong>Free Jewish Flash Cards</strong><span>Hebrew, brachos, mitzvos and Jewish life</span><span class="listen-action">Tap &amp; practice &rarr;</span></a>
        </div>
        <p><a class="holiday-all" href="/shop-flash-cards.html#buy-card-sets">Buy Jewish Flash Cards &amp; Learning Sets &rarr;</a></p>
      </div>
      <div class="beginner-guides" aria-label="Beginning a Jewish journey">
        <a href="/begin-keeping-kosher.html" class="beginner-card">
          <span class="beginner-picture beginner-kosher" aria-hidden="true"></span>
          <span class="beginner-copy"><strong>How to Begin Keeping Kosher</strong><span>Keeping Kosher Made Simple. Learn the basics, symbols and kitchen preparation.</span><span class="beginner-action">Start here &rarr;</span></span>
        </a>
        <a href="/begin-keeping-shabbos.html" class="beginner-card">
          <span class="beginner-picture beginner-shabbos" aria-hidden="true"></span>
          <span class="beginner-copy"><strong>How to Begin Keeping Shabbos</strong><span>Keeping Shabbos Made Simple. Discover the beauty of Shabbos and how to prepare.</span><span class="beginner-action">Start here &rarr;</span></span>
        </a>
      </div>
      <div class="jewishness-links">
        <div class="jewishness-group">
          <h3>Learn &amp; Grow</h3>
          <a href="/tefillah-torah.html#daily-tefillah">Daily Tefillah, Tehillim &amp; Torah <span aria-hidden="true">&rarr;</span></a>
          <a href="/tefillah-torah.html#jewish-thought">Jewish Thought, Hashkafa &amp; Mussar <span aria-hidden="true">&rarr;</span></a>
          <a href="/tefillah-torah.html#jewish-shiurim">Jewish Shiurim &amp; Torah Classes <span aria-hidden="true">&rarr;</span></a>
          <a href="/jewish-learning.html">Children's &amp; Jewish Education <span aria-hidden="true">&rarr;</span></a>
          <a href="/shop-flash-cards.html">Buy Jewish Flash Cards <span aria-hidden="true">&rarr;</span></a>
          <a href="/books.html">Seforim &amp; Jewish Books <span aria-hidden="true">&rarr;</span></a>
          <a href="/jewish-music.html">Jewish Music <span aria-hidden="true">&rarr;</span></a>
        </div>
        <div class="jewishness-group">
          <h3>Live Jewishly</h3>
          <a href="/holidays.html">Jewish Holidays &amp; Observances <span aria-hidden="true">&rarr;</span></a>
          <a href="/shabbos.html">Shabbos &amp; Yom Tov <span aria-hidden="true">&rarr;</span></a>
          <a href="https://www.myzmanim.com/search.aspx?lang=en" target="_blank" rel="external noopener">MyZmanim — local Jewish times <span aria-hidden="true">&rarr;</span></a>
          <a href="/keeping-kosher.html">Keeping Kosher, Food &amp; Symbols <span aria-hidden="true">&rarr;</span></a>
          <a href="/shabbos-appliances.html">Shabbos Appliances &amp; Kosher Kitchen <span aria-hidden="true">&rarr;</span></a>
          <a href="/sheitels.html">Sheitels &amp; Wigs <span aria-hidden="true">&rarr;</span></a>
          <a href="/tallis-tefillin.html">Tallis &amp; Tefillin <span aria-hidden="true">&rarr;</span></a>
        </div>
        <div class="jewishness-group">
          <h3>Give, Connect &amp; Shop</h3>
          <a href="/tzedakah.html">Tzedakah &amp; Maaser <span aria-hidden="true">&rarr;</span></a>
          <a href="/shul-directory.html">Donate or Add Your Favorite Shul <span aria-hidden="true">&rarr;</span></a>
          <a href="/gifts.html">Find Something Special — Gift Catalog <span aria-hidden="true">&rarr;</span></a>
          <a href="/shop.html">All Shopping Categories <span aria-hidden="true">&rarr;</span></a>
          <a href="/jewish-schools.html">Jewish Schools &amp; Teachers <span aria-hidden="true">&rarr;</span></a>
          <a href="/bulk.html">Bulk &amp; Custom Orders for Schools, Shuls &amp; Groups <span aria-hidden="true">&rarr;</span></a>
          <a href="/contact.html">Looking for Something? Tell Us <span aria-hidden="true">&rarr;</span></a>
        </div>
      </div>
    </section>
    <h2 class="quick-title">Categories to Choose From</h2>
    <nav class="quick picture-categories" aria-label="Categories to Choose From">""" + shopping_picture_links + """</nav>
    <p class="category-picture-note">Category images are illustrative. See products for actual items and availability.</p>

  </div>
</div>

<section class="gift-discovery" aria-label="Explore gifts from our partners">
  <div class="wrap">
    <h2>Explore Jewish Gifts</h2>
    <p class="gift-shopping-note">Explore Jewish gifts from many retailers. Buy directly from the seller; Bitachon Judaica may earn a commission through eligible affiliate links.</p>
    <p class="gift-shopping-note"><strong>Shmiras Einayim:</strong> Outside shopping sites may display images or videos of women or other content that does not meet your personal Torah standards. You can choose to stay here before visiting any outside website.</p>
    <nav class="gift-buttons" aria-label="Shop gift collections through ModernTribe">
      <a href="https://moderntribe.com/collections/jewish-gift-ideas?aff=324" target="_blank" rel="sponsored nofollow external noopener">Jewish Gifts <span aria-hidden="true">&#8599;</span></a>
      <a href="https://moderntribe.com/collections/under-25?aff=324" target="_blank" rel="sponsored nofollow external noopener">Gifts Under $25 <span aria-hidden="true">&#8599;</span></a>
      <a href="https://moderntribe.com/collections/personalized-gifts?aff=324" target="_blank" rel="sponsored nofollow external noopener">Personalized Gifts <span aria-hidden="true">&#8599;</span></a>
      <a href="https://moderntribe.com/collections/jewish_jewelry?aff=324" target="_blank" rel="sponsored nofollow external noopener">Jewish Jewelry <span aria-hidden="true">&#8599;</span></a>
      <a href="https://moderntribe.com/collections/jewish-wedding-gifts?aff=324" target="_blank" rel="sponsored nofollow external noopener">Wedding Gifts <span aria-hidden="true">&#8599;</span></a>
      <a href="https://moderntribe.com/collections/over-100?aff=324" target="_blank" rel="sponsored nofollow external noopener">Luxury Gifts <span aria-hidden="true">&#8599;</span></a>
      <a href="https://moderntribe.com?aff=324" target="_blank" rel="sponsored nofollow external noopener">Browse All ModernTribe Gifts <span aria-hidden="true">&#8599;</span></a>
    </nav>
    <p class="gift-shopping-note">Price limits are before shipping, taxes and personalization. View actual prices and availability at the retailer.</p>
    <div class="more-gift-shops">
      <h3>Featured Gift Partners</h3>
      <style>
        .featured-gift{display:grid;grid-template-columns:minmax(0,405px) minmax(0,1fr);gap:24px;align-items:center;background:#fff;border:1px solid #dce1e7;border-radius:10px;padding:24px;max-width:1040px;margin:24px auto;text-align:left}
        .featured-gift-media{display:flex;justify-content:center;gap:12px;min-width:0}
        .featured-gift-media figure{margin:0;min-width:0}
        .featured-gift-media figcaption{font-size:13px;line-height:1.5;text-align:center;color:#626b75;margin-top:6px}
        .featured-gift img{display:block;width:190px;max-width:100%;height:auto;object-fit:contain}.featured-gift-media > a img{width:230px}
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
      <p class="gift-shopping-note">Active shopping links open in a new tab, where you purchase directly from the retailer. Prices and availability may change. Bitachon Judaica may earn a commission on qualifying purchases through ModernTribe and Kosher Innovations affiliate links.</p>
    </div>
    """+home_gift_catalog+"""

  </div>
</section>
<section class="catalog-section" id="collection">
  <div class="wrap">
    <p class="collection-eyebrow">Original pieces and retailer collections</p>
    <div class="catalog-heading"><h2 class="sec-title collection-welcome" id="collection-heading">Handmade Jewish Items</h2><a class="collection-link" href="/handmade.html">Explore handmade items &amp; mezuzahs &rarr;</a></div>
    <p class="collection-intro">A small selection of original handmade pieces. Find many more mezuzahs and Judaica from retailers, with independent seller checkout and delivery.</p>
    <div id="products" class="cats"></div>
  </div>
</section>
<script src="/assets/store.js?v=20261229-handmade"></script>
<script>
window.BJ_HOME = true;
BJStore.renderHandmade("products", 8);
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
<script src="/assets/store.js?v=20261229-handmade"></script>
<script src="/assets/browse.js?v=20261229-hebrew-jewelry"></script>
""")
directory = f"""
<div class="wrap browse">
  <h1>Categories to Choose From</h1>
  <nav class="shopping-groups picture-categories" aria-label="Categories to Choose From">{shopping_picture_links}</nav>
  <p class="category-picture-note">Category images are illustrative. See products for actual items and availability.</p>
  <h2 class="catalog-group-title">Explore the full collection</h2>
</div>
"""
shop = (directory + grid(None)
        + band("For schools &amp; groups", "Bulk &amp; custom orders", "/bulk.html", "Request a quote"))
page("shop.html", "All Categories", shop)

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
            '<script src="/assets/store.js?v=20261229-handmade"></script>'
            '<script>BJStore.renderSearch("search");'
            'BJStore.renderFromQuery("products","cat-title");'
            'BJStore.renderCats("catnav", new URLSearchParams(location.search).get("c"))</script>')
page("category.html", "Browse Categories", category)

# ---- About (headline + paragraphs come from editable config) ----
about = """
<div class="page-hero" style="padding-top:26px"><span class="ey">Our Story</span><h1 id="about-quote">It began on my mirror</h1><div class="divider"></div></div>
<div class="prose">
  <div id="about-body">
    <p>Every morning I would wake up and write a few words where I would see them first thing: don't worry, Hashem knows what to do. Those little reminders carried me through hard mornings, and slowly they became something I wanted to share.</p>
    <p>Bitachon means knowing that Hashem is always there. That He created us, watches our every step, and knows everything before it happens. When you have bitachon, you don't have to worry, because even the hard is good. It is a lesson Hashem wants us to learn, and He is holding our hand through all of it.</p>
    <p>I shape every piece myself, from a lump of clay to a finished blessing for your home. No two are ever quite the same. My hope is simple: that each piece helps you remember Hashem and feel that He is with you.</p>
  </div>
""" + maaser_values + """
  <p class="center"><a href="/tzedakah.html">Explore Tzedakah &amp; Maaser</a></p>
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

# Sheitels and wigs: verified independent retailer links, no commission claimed until approved.
wig_budget = [
    direct_card("14-inch Short Wavy Synthetic Bob", "Short synthetic option with bangs; check cap sizing, color, and current price.", "https://shop.tiktok.com/us/pdp/bob-wig-aisi-hair-synthetic-short-curly-wavy-with-bangs-heat-resistant/1729385966654624662", "TikTok Shop — AISI Hair"),
    direct_card("14-inch Natural Black Shoulder-Length Bob", "Synthetic wavy bob with pre-cut lace. Confirm coverage and color.", "https://shop.tiktok.com/us/pdp/short-wavy-wig-by-aisi-with-brown-highlights-and-natural-hairline/1730881990407459178", "TikTok Shop — AISI Hair"),
    direct_card("12-inch Short Layered Synthetic Wig", "Short layered straight style with bangs; compare cap, fiber and color.", "https://shop.tiktok.com/us/pdp/aisi-hair-layered-short-wig-with-bangs-natural-straight-look/1729488937137837974", "TikTok Shop — AISI Hair"),
    direct_card("14-inch Curly Glueless Synthetic Wig", "A lower-cost synthetic style with bangs and multiple color options.", "https://shop.tiktok.com/us/pdp/14-inch-curly-wig-for-women-synthetic-full-machine-made/1731500879520305167", "TikTok Shop — GKtineke Hair"),
    direct_card("AISI Hair Wig Store", "Browse additional affordable synthetic wig styles directly in TikTok Shop.", "https://shop.tiktok.com/us/store/aisi-hair-wig/7495811416124655978/sort/4/bestselling", "TikTok Shop — AISI Hair"),
]
wig_human = [
    direct_card("Wiggins Ready-to-Wear Human Hair Bob", "Seller describes human hair and glueless construction in several short lengths. Hair origin and rabbinic suitability are not independently verified.", "https://shop.tiktok.com/us/pdp/bob-wig-wiggins-hair-human-hair-7x4-lace-closure-short-straight-10-14-inch/1729408668898595240", "TikTok Shop — Wiggins Hair"),
    direct_card("Reshine Human Hair Bob", "Seller describes human hair in a straight bob with lace construction. Verify actual hair origin and coverage.", "https://shop.tiktok.com/us/pdp/reshine-premium-human-hair-bob-straight-wig-12-inch-5x7-lace-frontal/1731708830221111955", "TikTok Shop — Reshine Hair"),
    direct_card("Fortune Wigs Outlet", "Compare discounted new human-hair wigs and styles with current seller pricing.", "https://fortunewigs.com/collections/deals-in-the-outlet", "Fortune Wigs"),
    direct_card("Fortune Wigs — Pre-Owned", "Explore the seller's professionally inspected pre-owned options and condition descriptions.", "https://fortunewigs.com/collections/fortune-pre-owned", "Fortune Wigs"),
    direct_card("Fortune Mazali Wig Collection", "Silk and lace top human-hair collections, with personalized styles.", "https://fortunewigs.com/pages/the-mazali-wig", "Fortune Wigs"),
]
# Curated wig style previews link directly to original seller photos and available demonstrations.
# No third-party images or videos are copied; these are not yet commission links.
wig_natural_human = [
    direct_card("Natural Chocolate Brown Long Bob", "Irresistible Me lists a 12-inch human-hair full-lace wig.", "https://shop.tiktok.com/us/pdp/long-bob-human-hair-wig-by-irresistible-me-12-chocolate-brown/1730956407299019048", "TikTok Shop · Irresistible Me"),
    direct_card("Tanisha Layered Brunette Bob", "Jessie's Wig describes a Remy human-hair bob with mono and lace construction.", "https://shop.tiktok.com/us/pdp/jessies-wig-tanisha-brunette-brown-glueless-bob-wig-13x5-lace/1732563190213677611", "TikTok Shop · Jessie's Wig"),
    direct_card("Chocolate Brown Long Deep Waves", "The listing describes human hair with a lace front. Check coverage and lengths.", "https://shop.tiktok.com/us/pdp/chocolate-brown-lace-front-wig-13x6-hd-deep-wave-200-density/1732351009093751566", "TikTok Shop"),
    direct_card("Jana Light Blonde Waves", "Jessie's Wig lists an 18-inch light blonde balayage human-hair lace wig.", "https://shop.tiktok.com/us/pdp/jessies-wig-jana-gluless-light-blonde-balayage-wavy/1732841631375331883", "TikTok Shop · Jessie's Wig"),
    direct_card("Soft Copper Brown Glueless Wig", "Recool lists human hair in straight or body-wave options.", "https://shop.tiktok.com/us/pdp/wig-recool-6x5-hd-lace-closure-copper-brown-glueless-human-hair/1730395641588257359", "TikTok Shop · Recool"),
]
wig_natural_synthetic = [
    direct_card("Marnie Chocolate Brown Layered Bob", "A 14-inch synthetic bob with face-framing layers and lace front.", "https://shop.tiktok.com/us/pdp/marnie-14-inch-bob-lace-front-wig-heat-resistant-natural/1732715479791276356", "TikTok Shop · OnNat"),
    direct_card("Ellie Dark Chocolate Brown Layers", "A longer, 18-inch synthetic wig with blowout-style layers.", "https://shop.tiktok.com/us/pdp/ellie-onnat-dark-chocolate-wig-18-inch-heat-resistant/1732859960511467844", "TikTok Shop · OnNat"),
    direct_card("Stella Soft Rooted Blonde Waves", "An 18-inch synthetic loose-wave style with a lace front.", "https://shop.tiktok.com/us/pdp/stella-wig-18-inch-beige-blonde-heat-resistant-natural-look/1732859966616080708", "TikTok Shop · OnNat"),
    direct_card("Outre Everyday Loose-Wave Wig", "A synthetic lace-front style with soft waves and multiple listed shades.", "https://shop.tiktok.com/us/pdp/lace-front-wig-by-outre-every-wear-hd-every-42-loose-wave-20/1729601537904054284", "TikTok Shop · Outre"),
    direct_card("Natural Long Straight Layered Wig", "A full synthetic wig with a middle part; compare brown and black options.", "https://shop.tiktok.com/us/pdp/middle-part-layered-straight-lace-front-wig-for-women/1732723903572971810", "TikTok Shop · Smooth Flair Wigs"),
]
wig_blends = [
    direct_card("Hannah Honey Brown with Highlights", "OnNat describes a 16-inch human-hair and synthetic blend with curtain bangs.", "https://shop.tiktok.com/us/pdp/hannah-onnat-shaggy-cut-wig-16-honey-brown-salon-style/1732761461301940548", "TikTok Shop · OnNat"),
    direct_card("Brown Sugar Straight Bob with Bangs", "Mane Concept lists a 14-inch human-hair blend with a full cap.", "https://shop.tiktok.com/us/pdp/wig-mane-concept-brown-sugar-bs136-human-hair-blend-14-with-bangs/1729555771303432891", "TikTok Shop · Mane Concept"),
    direct_card("Outre Glueless Blended Lace Bob", "A straight bob listed as a human-hair blend; compare current shades and measurements.", "https://shop.tiktok.com/us/pdp/outre-glueless-lace-closure-wig-100-human-hair-black-vanilla-bean-color/1731828945120301068", "TikTok Shop · Outre"),
    direct_card("Topshe Ash Blonde and Brown Shoulder-Length Wig", "The seller lists a human-hair and fiber blend with dark roots and highlights.", "https://shop.tiktok.com/us/pdp/blend-hair-wig-14-inch-lace-front-ash-blonde-brown-topshe/1732606906569561052", "TikTok Shop · Topshe"),
    direct_card("Janet Collection Straight Glueless Wig", "Listed as human-hair blend with 360 lace; compare chocolate and caramel shades.", "https://shop.tiktok.com/us/pdp/lace-front-wig-by-janet-collection-human-hair-blend-360-glueless-melt/1730419207086576315", "TikTok Shop · Janet Collection"),
    direct_card("Platinum Blonde with Ash Brown Roots", "A straight lace wig listed as a human-hair and synthetic fiber blend.", "https://shop.tiktok.com/us/pdp/hd-lace-wig-platinum-blonde-with-ash-brown-roots-20-straight/1732871424140087302", "TikTok Shop"),
]
wig_silver = [
    direct_card("Salt and Pepper Human-Hair Layered Bob", "Luvme lists a 10-inch gray human-hair bob with pre-cut lace.", "https://shop.tiktok.com/us/pdp/luvme-salt-pepper-100-human-hair-bob-wig-glueless-grey/1732380240886076366", "TikTok Shop · Luvme"),
    direct_card("Salt and Pepper Side-Part Human-Hair Bob", "Irresistible Me describes a 10-inch full-lace human-hair style.", "https://shop.tiktok.com/us/pdp/long-bob-side-part-wig-natural-look-easy-manageability/1732135943577440552", "TikTok Shop · Irresistible Me"),
    direct_card("Short Salt and Pepper Wavy Pixie", "Zury Sis lists a short human-hair full wig with a wavy cut.", "https://shop.tiktok.com/us/pdp/zury-sis-ms-wisdom-salt-pepper-100-human-hair-full-wig/1732114897517842444", "TikTok Shop · Zury Sis"),
    direct_card("Silver and Black Layered Pixie", "A short synthetic style described with a dark base and silver highlights.", "https://shop.tiktok.com/us/pdp/8-inch-short-shaggy-wig-gray-brown-gradient-party-wig/1732553893421552260", "TikTok Shop"),
    direct_card("Brown with Gray Highlights, Soft Waves", "Topshe lists a medium-length glueless synthetic lace-front wig.", "https://shop.tiktok.com/us/pdp/topshe-classic-wavy-wig-brown-gray-highlights-glueless/1732757391062503914", "TikTok Shop · Topshe"),
    direct_card("Ash Brown with Silver-Beige Streaks", "Kouya lists a long straight synthetic lace-front style with brown roots.", "https://shop.tiktok.com/us/pdp/1732838084162065283", "TikTok Shop · KOUYA"),
    direct_card("Alma Brown, Silver and Blonde Layered Bob", "Wigyy lists a short synthetic layered bob with several silver and blonde tones.", "https://shop.tiktok.com/us/pdp/alma-short-brown-wig-for-women-soft-long-lasting-no-shedding/1732023768213262360", "TikTok Shop · Wigyy"),
    direct_card("Elsa Icy Silver Blonde with Dark Roots", "HairQueenLA lists a long layered synthetic lace-front style with wispy bangs.", "https://shop.tiktok.com/us/pdp/elsa-synthetic-wig-high-quality-fiber-natural-look-feel/1732746585633690211", "TikTok Shop · HairQueenLA"),
    direct_card("Flow Silver Blonde Rooted or Brown", "A medium-length synthetic style with a lace front and monofilament part; compare listed shades.", "https://shop.tiktok.com/us/pdp/flow-synthetic-lace-front-wig-mono-part-heat-friendly/1732641283001651530", "TikTok Shop"),
]
wig_luxury = [
    direct_card("Milano — Human Hair Wig Collection", "Browse premium human-hair full wigs by cap, length and color.", "https://milanowigs.com/collections/wigs", "Milano Wigs"),
    direct_card("Milano — Bridal Sheitels", "A dedicated bridal collection; ask about fit, personalization and return terms.", "https://milanowigs.com/collections/bridal-sheitels", "Milano Wigs"),
    direct_card("Freeda — Linda Short Sheitel", "Seller describes a short European human-hair wig; confirm fit, origin and stock.", "https://www.freeda.com/products/linda-dark-brown-multi-directional-size-m-virgin-european-human-hair-wigs-sheitel", "Freeda Wigs"),
    direct_card("Freeda — Rina Layered Sheitel", "Seller describes a longer layered human-hair style with skin top.", "https://www.freeda.com/products/rina-brown-with-highlights-skin-top-size-m-virgin-european-human-hair-sheitel-wig", "Freeda Wigs"),
    direct_card("DiNi Wigs", "Luxury pre-cut or made-to-order pieces with virtual or in-person fitting options.", "https://diniwigs.com/", "DiNi Wigs"),
    direct_card("Shuly Wigs", "Explore the seller's sheitel collections and private fitting services.", "https://shulywigs.com/wigs-for-orthodox-jewish-women/", "Shuly Wigs"),
    direct_card("Yaffa Wigs", "Premium human-hair wigs and personalized fitting through the seller.", "https://yaffawigs.com/", "Yaffa Wigs"),
    direct_card("Sary Wigs", "Custom European human-hair wig styles, appointments and care services.", "https://www.sarywigs.com/", "Sary Wigs"),
    direct_card("Gali’s Couture Wigs", "Custom wigs and personalized cut and styling consultations.", "https://www.galiscouturewigs.com/", "Gali’s Couture Wigs"),
    direct_card("Sheitel.com — Wig Styles", "Compare short, long, straight and wavy options and request the seller's fitting guidance.", "https://sheitel.com/wig-styles/", "Sheitel.com"),
    direct_card("Olokey — Silk Top Brown Wig", "Explore the specific seller listing; ask for origin documentation and any relevant current certification.", "https://olokeywigs.com/espresso-glazed-brown-wig-2-brown-wig-silk-top-wig-wefted-back-cap-european-hair-wig-22-inch-brown-wig-layered-brunette-wig?limit=100", "Olokey Wigs"),
    direct_card("Maven Mane — Custom Wig Collection", "Luxury custom human-hair wigs and fitting services; verify whether the seller suits your requirements.", "https://www.mavenmane.com/pages/maven-wigs", "Maven Mane"),
]
wig_extras = [
    direct_card("Milano — Wig Care &amp; Styling Tools", "Brushes, wig-care products, styling and storage accessories.", "https://milanowigs.com/collections/shop-all-styling", "Milano Wigs"),
]
wig_body = '<section class="wrap holiday-shop"><p class="charity-intro">Find a wig or sheitel suited to your individual needs and budget, from affordable synthetic styles and blends to premium human-hair and custom options.</p><nav class="gift-buttons" aria-label="Wig and sheitel departments"><a href="#natural-human">Natural-Looking Human Hair</a><a href="#natural-synthetic">Synthetic Wigs</a><a href="#hair-blends">Human Hair &amp; Fiber Blends</a><a href="#silver-gray">Silver, Gray &amp; Salt-and-Pepper</a><a href="#affordable-wigs">More Affordable TikTok Finds</a><a href="#human-hair-wigs">Human Hair &amp; Outlet Finds</a><a href="#luxury-sheitels">Premium &amp; Luxury Sheitels</a><a href="#wig-care">Wig Care &amp; Accessories</a></nav><div class="charity-disclaimer"><strong>Before you buy:</strong> Ask your Rav about acceptable hair origin, covering and the standards followed in your community. A vendor description, material label or marketplace listing is not independent proof of kosher certification. Confirm cap size, coverage, actual material, returns, custom-order terms and delivery directly with the seller. <strong>Shmiras Einayim:</strong> Outside seller sites, including TikTok, may contain photos or videos of women. Choose to stay here if that does not meet your personal Torah standards.</div><p class="holiday-disclosure">These are direct retailer links, not yet commission-paying links. We are seeking paid affiliate or referral arrangements. Each retailer handles its own checkout, fitting, shipping and returns; no wigs are held or fulfilled by Bitachon Judaica.</p><p class="charity-intro"><strong>Style preview:</strong> Select a listing to see the original seller photos, available demonstrations and material details. We will feature seller media here only when authorized. Materials and hair origin are seller descriptions, not independent verification.</p>' + music_learning_section("natural-human","Natural-Looking Human Hair",wig_natural_human) + music_learning_section("natural-synthetic","Synthetic Wigs",wig_natural_synthetic) + music_learning_section("hair-blends","Human Hair &amp; Synthetic Fiber Blends",wig_blends) + music_learning_section("silver-gray","Silver, Gray, Salt-and-Pepper &amp; Highlights",wig_silver) + music_learning_section("affordable-wigs","Affordable Wigs — TikTok Shop",wig_budget) + music_learning_section("human-hair-wigs","Human Hair &amp; Outlet Options",wig_human) + music_learning_section("luxury-sheitels","Premium &amp; Luxury Sheitels",wig_luxury) + music_learning_section("wig-care","Wig Care &amp; Accessories",wig_extras) + '<p><a class="collection-link" href="/contact.html">Looking for a particular wig or supplier? Tell us &rarr;</a></p>'+dept_end+'</section>'
page("sheitels.html", "Sheitels &amp; Wigs", hero("Find the right fit and style", "Sheitels &amp; Wigs", "Affordable finds, human hair, custom and luxury sheitels, plus wig care.")+wig_body)

# Maternity, nursing and baby goods; no direct inventory or fulfillment.
maternity_clothing = [
    direct_card("Hindy’s — Modest Maternity Dresses", "Compare everyday and occasion dresses, jumpers and comfortable pregnancy styles.", "https://www.maternityapparel.com/dresses", "Hindy’s Maternity"),
    direct_card("Hindy’s — Everyday Maternity Clothing", "Maternity tops, skirts, separates and dresses.", "https://www.maternityapparel.com/Daywear/?fullSite=1", "Hindy’s Maternity"),
    direct_card("Hindy’s — Modest Maternity Top", "A specific modest maternity top; check current size and color.", "https://www.maternityapparel.com/seamed-modest-maternity-top/", "Hindy’s Maternity"),
    direct_card("Mamala — Maternity &amp; Nursing Dress", "A multipurpose pregnancy and nursing dress; check layering, sizing and shipping.", "https://mamalamaternity.com/product/maternity-nursing-dress/", "Mamala Maternity"),
    direct_card("Avishag Arbel — Modest Maternity Collection", "Browse maternity and nursing-friendly clothing; check sleeve length and coverage.", "https://www.avishagarbel.com/conservative-2", "Avishag Arbel"),
    direct_card("Kindred Bravely — Maternity Clothing", "Browse pregnancy tops, bottoms, dresses and lounge styles.", "https://www.kindredbravely.com/collections/maternity-clothing", "Kindred Bravely"),
    direct_card("Dainty Jewells — Maternity-Friendly Dresses", "Compare long dresses and dressier occasion styles; confirm actual fit.", "https://store.daintyjewells.com/catalog/category/modest-dresses/maternity-friendly-dresses/", "Dainty Jewells"),
]
nursing_clothing = [
    direct_card("Hindy’s — Nursing Nightgowns", "Nursing-friendly clothing for home.", "https://www.maternityapparel.com/nursing/", "Hindy’s Maternity"),
    direct_card("Avishag Arbel — Nursing Dresses", "Nursing-access dresses in a range of styles.", "https://www.avishagarbel.com/nursing-dresses", "Avishag Arbel"),
    direct_card("Thomas Smith Wear — Modest Nursing Dresses", "Modest nursing-friendly options and dresses for occasions.", "https://www.thomassmithwear.com/collections/modest-nursing-dresses", "Thomas Smith Wear"),
    direct_card("Kindred Bravely — Nursing &amp; Pumping Tops", "Browse tops with nursing and pumping access.", "https://www.kindredbravely.com/collections/nursing-pumping-tops", "Kindred Bravely"),
    direct_card("Kindred Bravely — Nursing Bras", "Nursing and pumping bra options; compare size and style.", "https://www.kindredbravely.com/collections/nursing-bras", "Kindred Bravely"),
    direct_card("Kindred Bravely — Postpartum Essentials", "Browse postpartum clothing and comfortable basics.", "https://www.kindredbravely.com/collections/postpartum-stage", "Kindred Bravely"),
]
nursery_items = [
    direct_card("Delta Children Essex 4-in-1 Convertible Crib", "Compare crib dimensions, current model, accessories and conversion-kit requirements.", "https://www.babylist.com/gp/delta-children-essex-4-in-1-convertible-baby-crib/19782", "Babylist"),
    direct_card("Babyletto Hudson 3-in-1 Convertible Crib", "A full-size crib with a convertible design; check exact model and mattress requirements.", "https://www.babylist.com/gp/babyletto-hudson-3-in-1-convertible-crib-with-conversion-kit/13740/22003", "Babylist"),
    direct_card("Babyletto Scoot Crib &amp; Dresser Bundle", "Coordinated crib and changing dresser bundle; check delivery, parts and current specifications.", "https://www.babylist.com/gp/babyletto-scoot-crib-dresser-bundle/25816/1212668", "Babylist"),
    direct_card("Babyletto Kiwi Recliner &amp; Swivel Glider", "Nursery chair for an awake caregiver; not an infant sleep surface.", "https://www.babylist.com/gp/babyletto-kiwi-manual-recliner-and-swivel-glider/78269/2775475", "Babylist"),
    direct_card("Compare Baby Cribs", "Explore full-size and mini-cribs from multiple manufacturers; verify each exact model.", "https://www.babylist.com/store/cribs", "Babylist"),
    direct_card("Newton Baby — Crib Mattress", "Compare mattress sizes and firmness; verify tight fit in your particular crib.", "https://www.newtonbaby.com/products/newton-crib-mattress/", "Newton Baby"),
    direct_card("Nursery Furniture Sets", "Compare dressers, storage, cribs, changing tables and gliders.", "https://www.babylist.com/store/nursery-furniture", "Babylist"),
    direct_card("Dressers &amp; Changing Tables", "Compare nursery storage and changing furniture; follow anchoring and installation instructions.", "https://www.babylist.com/store/dressers-and-changers", "Babylist"),
]
travel_baby = [
    direct_card("UPPAbaby Vista V3 Stroller", "A premium configurable stroller; confirm the seat, age/size limits, infant accessories and compatibility.", "https://uppababy.com/strollers/full-size/vista-v3/", "UPPAbaby"),
    direct_card("UPPAbaby Vista V3 &amp; Mesa V3 Travel System", "Stroller and Mesa V3 infant car-seat bundle; confirm exact model, included base and recall status.", "https://www.babylist.com/gp/uppababy-vista-v3-stroller-mesa-v3-infant-car-seat-travel-system/74944/2537880", "Babylist"),
    direct_card("Strollers for Infants &amp; Toddlers", "Compare compact, full-size, double and travel stroller options.", "https://www.babylist.com/store/strollers", "Babylist"),
    direct_card("Infant Car Seats &amp; Convertible Car Seats", "Compare car seats according to your child's age, height, weight, vehicle and manufacturer instructions.", "https://www.babylist.com/store/car-seats", "Babylist"),
    direct_card("Travel Systems &amp; Stroller Bundles", "Compare budget and premium stroller/car-seat combinations.", "https://www.babylist.com/store/travel-systems", "Babylist"),
    direct_card("Target — Stroller Collections", "Browse additional stroller brands and price points; check exact products and delivery.", "https://www.target.com/c/strollers-baby/-/N-5xtk7", "Target"),
]
baby_essentials = [
    direct_card("High Chairs", "Compare high-chair sizes, feeding configurations and current prices; follow all manufacturer restraint and age instructions.", "https://www.babylist.com/store/high-chairs", "Babylist"),
    direct_card("Bottle &amp; Feeding Supplies", "Compare bottles, sterilizers, feeding accessories and high chairs.", "https://www.babylist.com/store/high-chairs-bottles-appliances", "Babylist"),
    direct_card("Diapers &amp; Newborn Essentials", "Browse newborn diaper sizes, cloth and disposable choices, and refill packs.", "https://www.babylist.com/store/diapers", "Babylist"),
    direct_card("Newborn &amp; Baby Clothing", "Shop age-appropriate everyday clothing and outfits.", "https://www.babylist.com/store/clothing", "Babylist"),
    direct_card("Target — Baby Department", "Compare baby gear, feeding, nursery and everyday essentials.", "https://www.target.com/c/baby/-/N-5xtly", "Target"),
]
jewish_baby_gifts = [
    mt_card("Jewish Baby Gifts", "Explore baby celebration gifts and practical items directly from ModernTribe.", "collections/baby-gifts"),
    mt_card("Jewish Baby Onesies", "Explore newborn and infant Jewish-themed clothing sizes.", "collections/baby-onesie"),
    mt_card("Jewish Baby Books &amp; Gifts", "Browse books and age-appropriate gifts for little learners.", "collections/jewish-gifts-for-kids"),
    mt_card("Noah’s Ark Tzedakah Box", "A keepsake gift for a child's room; use with appropriate adult supervision.", "products/noahs-ark-tzedakah-box"),
]
maternity_body='<section class="wrap holiday-shop"><p class="charity-intro">Everything for mothers-to-be, nursing mothers, newborns and growing families. From affordable basics to larger nursery purchases.</p><nav class="gift-buttons" aria-label="Maternity and baby departments"><a href="#pregnancy-clothing">Pregnancy Clothing</a><a href="#nursing-clothing">Nursing &amp; Postpartum Clothing</a><a href="#nursery-furniture">Cribs &amp; Nursery Furniture</a><a href="#strollers-car-seats">Strollers &amp; Car Seats</a><a href="#baby-essentials">Feeding &amp; Baby Essentials</a><a href="#jewish-baby-gifts">Jewish Baby Gifts</a></nav><p class="holiday-disclosure"><strong>Shmiras Einayim:</strong> Outside maternity and nursing clothing shops may display models; choose to stay here if that does not meet your personal Torah standards.</p>'+dept_disclosure+music_learning_section("pregnancy-clothing","Maternity &amp; Pregnancy Clothing",maternity_clothing)+music_learning_section("nursing-clothing","Nursing &amp; Postpartum Clothing",nursing_clothing)+'<div class="charity-disclaimer"><strong>Baby gear safety:</strong> Always check the exact model against <a href="https://www.cpsc.gov/Recalls" target="_blank" rel="external noopener">CPSC product recalls</a> and follow the manufacturer’s instructions. For sleep, keep baby on their back on a firm, flat, bare sleep surface; no pillows, loose blankets, bumpers or toys in the sleep space. Read <a href="https://www.cpsc.gov/SafeSleep" target="_blank" rel="external noopener">CPSC Safe Sleep guidance</a>. For car seats use <a href="https://www.nhtsa.gov/vehicle-safety/car-seats-and-booster-seats" target="_blank" rel="external noopener">NHTSA car seat safety guidance</a> and check <a href="https://www.nhtsa.gov/recalls" target="_blank" rel="external noopener">NHTSA recalls</a>. Product links are shopping destinations, not an independent safety certification.</div>'+music_learning_section("nursery-furniture","Cribs, Mattresses &amp; Nursery Furniture",nursery_items)+music_learning_section("strollers-car-seats","Strollers, Car Seats &amp; Travel Systems",travel_baby)+music_learning_section("baby-essentials","Feeding, Diapers &amp; Everyday Baby Essentials",baby_essentials)+music_learning_section("jewish-baby-gifts","Jewish Baby Gifts &amp; Celebrations",jewish_baby_gifts)+'<p><a class="collection-link" href="/browse.html?group=baby">Explore original Bitachon Judaica baby gifts &rarr;</a></p>'+dept_end+'</section>'
page("maternity-baby.html","Maternity, Nursing &amp; Baby",hero("Everything for your growing family","Maternity, Nursing &amp; Baby","From modest pregnancy and nursing clothes to cribs, furniture, travel gear and baby basics.")+maternity_body)

# Larger retailer-provided mezuzah selection grouped with the original handmade pieces.
mezuzah_collection = [item for item in all_gift_items if re.search(r"mezu[zs]",html.unescape(item[0]),re.I)]
other_handmade_gifts = [item for item in all_gift_items if item not in mezuzah_collection and re.search(r"handmade|hand-painted|hand painted|handcrafted",html.unescape(item[0]),re.I)][:16]
handmade_body = '<section class="wrap holiday-shop"><p class="charity-intro">Explore beautiful mezuzah cases and Jewish artisan gifts from independent retailers, along with available original Bitachon Judaica handmade pieces.</p><nav class="gift-buttons" aria-label="Handmade Jewish items"><a href="#retailer-mezuzahs">Browse the Mezuzah Collection</a><a href="#artisan-gifts">More Handmade &amp; Artisan Gift Ideas</a><a href="#original-handmade">Original Handmade Pieces</a></nav><p class="holiday-disclosure">Retailer listings are fulfilled by the seller. Confirm materials and whether an item is actually handmade in its product description. Mezuzah cases do not generally include a kosher scroll; confirm the exact contents and ask your Rav or sofer about the parchment.</p>'+dept_disclosure+'<h2 class="observance-title" id="retailer-mezuzahs">Mezuzahs &amp; Mezuzah Cases from Retailers</h2><p><a class="holiday-all" href="https://moderntribe.com/collections/mezuzah-cases?aff=324" target="_blank" rel="sponsored nofollow external noopener">Explore all ModernTribe mezuzah cases &rarr;</a></p>'+shop_dept_cards(mezuzah_collection)+'<h2 class="observance-title" id="artisan-gifts">Handmade &amp; Artisan Gift Ideas</h2>'+shop_dept_cards(other_handmade_gifts)+'<h2 class="observance-title" id="original-handmade">Original Bitachon Judaica Handmade Pieces</h2><p class="holiday-disclosure">Our existing one-of-a-kind pieces are a limited collection; availability must be confirmed before ordering. We do not promise to make new pieces or accept custom manufacturing orders. Ask about the item pictured.</p><div id="handmade-products" class="cats"></div><p><a class="collection-link" href="/shop.html">View all shopping categories &rarr;</a></p></section><script src="/assets/store.js?v=20261229-handmade"></script><script>BJStore.renderHandmade("handmade-products");</script>'
page("handmade.html", "Handmade Jewish Items &amp; Mezuzahs", hero("Beautiful Jewish craftsmanship", "Handmade Jewish Items &amp; Mezuzahs", "Browse many retailer mezuzah cases, artisan gifts and the limited original handmade collection.") + handmade_body)

# Curated unusual gifts using the existing approved retailer product links.
def unique_selection(titles):
    lookup = {html.unescape(x[0]): x for x in all_gift_items if x[4]}
    return [lookup[t] for t in titles]
unique_fun = unique_selection(["Jewish Wisdom Ball", "Yiddish Word Magnets", "Two Jews Three Opinions Game", "Yiddish Insults Mug", "Kvetch Notepad", "The 100 Most Jewish Foods: 500-Piece Circular Puzzle", "Handmade Star of David Kaleidoscope by Israel Museum", "Pawsitively Jewish 2027 Dog Calendar"])
unique_personal = unique_selection(["Personalized Hebrew Name Puzzle", "Personalized Alef-Beis Print", "Song of Songs 3:4 Personalized Love Heart Print", "Personalized Mosaic Blessing for a Daughter Print", "Personalized Potato Latkes Hanukkah Platter With Family Name", "Hebrew Small Initial Link Necklace - (Sterling Silver, Gold-Plated or Two-Tone)"])
unique_luxury = unique_selection(["Healing Prayer Wheel Necklace by Emily Rosenfeld", "Seven Species Lazy Susan", "Ancient Israel Coin Dreidel", "24k Gold and Silver-Plated Carousel Dreidel", "Pro Baseball Bat Menorah", "Darth Vader PEZuzah", "Handmade Walnut Challah Tray", "Porcelain Blue Bird Menorah"])
unique_practical = unique_selection(["KosherLamp 360", "Shabbos Toothbrush", "Jewish Foods Kitchen Towel", "Mahjong Bowl with Heart Spoon", "Mahjong Kitchen Towel", "Full Circle Walnut Matchbox by Interplay Designs - (Choice of Design)"])
unique_body = '<section class="wrap holiday-shop"><p class="charity-intro">What do you give someone who already has everything? Something wonderfully unexpected, personally meaningful, or simply fun.</p><nav class="gift-buttons" aria-label="Unique gift departments"><a href="#clever-gifts">Clever &amp; Fun Finds</a><a href="#personal-gifts">Personalized Treasures</a><a href="#unexpected-gifts">Unexpected Showpieces</a><a href="#useful-gifts">Practical Surprises</a></nav>'+dept_disclosure+music_learning_section("clever-gifts","Clever, Fun &amp; Conversation-Starters",unique_fun)+music_learning_section("personal-gifts","Personalized &amp; Meaningful Gifts",unique_personal)+music_learning_section("unexpected-gifts","Unusual Showpieces &amp; Collectibles",unique_luxury)+music_learning_section("useful-gifts","Surprisingly Useful Jewish Home Gifts",unique_practical)+'<p><a class="collection-link" href="/gifts.html">Explore hundreds more gifts &rarr;</a></p>'+dept_end+'</section>'
page("unique-gifts.html","Unique Gifts for the Person Who Has Everything",hero("Delight them with something unexpected","For the Person Who Has Everything","Unique gifts, clever finds, personal keepsakes and extraordinary conversation pieces.")+unique_body)

# Paid affiliate links only for personalized gifts; retailer takes care of production and delivery.
personalized_items = [x for x in all_gift_items if x[4] and re.search(r"personaliz|custom hebrew|initial necklace|initial link|monogram",html.unescape(x[0]),re.I)]
personalized_jewelry = [x for x in personalized_items if re.search(r"necklace|tallit clips",x[0],re.I)]
personalized_kids = [x for x in personalized_items if re.search(r"puzzle|alef|sports|lion|rainbow|cars|wooden block|hearts mezuzah",x[0],re.I) and x not in personalized_jewelry]
personalized_home = [x for x in personalized_items if x not in personalized_jewelry and x not in personalized_kids and "Marzipan" not in x[0]]
personalized_apparel = [
    mt_card("I Found the Afikomen — Add Your Name", "Personalize the child's printed Passover T-shirt with their name; choose size and preview the design.", "products/youth-short-sleeve-t-shirt"),
    mt_card("Louelle — Embroidered Baby Bibs", "Compare embroidered names and font options on festive bibs. Check the current selection and availability.", "collections/louelle"),
]
hebrew_name_jewelry = [
    mt_card("Hebrew Name Necklace (Sterling Silver or Gold-Plated)", "A personal Hebrew name in two finishes. Custom made by the jeweler; check delivery time.", "products/hebrew-name-necklace-silver-or-gold"),
    mt_card("Ava Hebrew Nameplate Necklace", "A modern nameplate in sterling silver, gold-plated or two-tone finishes; up to ten letters.", "products/ava-hebrew-nameplate-necklace-sterling-silver-gold-vermeil-or-two-tone"),
    mt_card("Galia Hebrew Nameplate Necklace", "A beautiful personalized Hebrew nameplate in several metal finishes; confirm spelling before ordering.", "products/hebrew-nameplate-necklace-sterling-silver-gold-plated-or-two-tone"),
    mt_card("Custom Hebrew Name Necklace (14k Gold, Gold-Plated or Silver)", "Choose an elegant Hebrew name up to five letters and your preferred metal.", "products/custom-hebrew-name-necklace-gold-vermeil-or-solid-gold"),
    mt_card("Men's Personalized Hebrew Name Bar Necklace", "Sterling silver bar pendant with custom Hebrew letters; choice of chain or cord.", "products/personalized-hebrew-name-bar-necklace-for-men-by-emily-rosenfeld"),
]
hebrew_words_jewelry = [
    mt_card("Personalize Your Own Bitachon Necklace", "Choose a meaningful Hebrew or English word up to eight letters on the Taly necklace. Examples: ביטחון (Bitachon, trust), אמונה (Emunah, faith), or אהבה (Ahava, love). Confirm the lettering with the jeweler.", "products/taly-initial-necklace-silver-or-gold-up-to-6-letters"),
    mt_card("Emunah (Faith) Necklace", "Sterling silver pendant by MarLa Studio, a reminder of faith.", "products/emunah-faith-necklace-by-marla-studio-sterling-silver"),
    mt_card("Ahava (Love) Vignette Necklace", "The Hebrew word for love carved into a framed sterling silver pendant by Emily Rosenfeld.", "products/ahava-vignette-necklace-by-emily-rosenfeld"),
    mt_card("Gam Zeh Ya'avor (This Too Shall Pass)", "A sterling silver pendant from MarLa Studio with Hebrew on one side and English on the other.", "products/this-too-shall-pass-necklace-by-marla-studio-sterling-silver"),
    mt_card("Ani L'Dodi V'Dodi Li (I Am My Beloved's)", "Sterling silver necklace engraved with the Hebrew words from Shir HaShirim.", "products/ani_ldodi_keyneck"),
]
hebrew_jewelry_body = '<section class="wrap holiday-shop"><p class="charity-intro">Wear your Hebrew name or carry a little reminder of what matters most. Choose a name, a meaningful word, or a beautiful saying.</p><nav class="gift-buttons" aria-label="Hebrew necklace categories"><a href="#hebrew-names">Hebrew Name Necklaces</a><a href="#meaningful-words">Bitachon, Emunah &amp; Meaningful Words</a></nav>'+dept_disclosure+'<h2 class="observance-title" id="hebrew-names">Hebrew Name Necklaces</h2>'+shop_dept_cards(hebrew_name_jewelry,"Buy from retailer")+'<h2 class="observance-title" id="meaningful-words">Bitachon, Emunah &amp; Meaningful Words</h2>'+shop_dept_cards(hebrew_words_jewelry,"Buy from retailer")+'<p class="holiday-disclosure">For personalized pieces, confirm the exact Hebrew spelling, character limit, material, delivery time and return policy directly with the retailer. The Bitachon option is a customizable necklace, not a ready-made Bitachon design.</p><p><a class="holiday-all" href="https://moderntribe.com/collections/personalized-jewelry?aff=324" target="_blank" rel="sponsored nofollow external noopener">Browse more Hebrew name jewelry &rarr;</a></p><p><a class="collection-link" href="/personalized-gifts.html">More Personalized Gifts &rarr;</a> &nbsp; <a class="collection-link" href="/browse.html?group=jewelry">More Jewish Jewelry &rarr;</a></p>'+dept_end+'</section>'
page("hebrew-jewelry.html","Hebrew Name Necklaces &amp; Meaningful Words",hero("Wear a name, wear meaning","Hebrew Name Necklaces &amp; Meaningful Words","Personalized Hebrew names, Bitachon, Emunah, Ahava and meaningful sayings.")+hebrew_jewelry_body)
personalized_body = '<section class="wrap holiday-shop"><p class="charity-intro">Make a gift truly theirs. Add a name, initials, a family name or a meaningful message. Choose from custom printing, embroidery, monograms, personalized art, jewelry and Judaica.</p><nav class="gift-buttons" aria-label="Personalized gift departments"><a href="#custom-clothing">Personalized Clothing &amp; Embroidery</a><a href="/hebrew-jewelry.html">Hebrew Names, Bitachon &amp; Meaningful Necklaces</a><a href="#custom-jewelry">Monograms &amp; Name Jewelry</a><a href="#custom-kids">Children &amp; Family</a><a href="#custom-judaica">Personalized Judaica &amp; Keepsakes</a></nav>'+dept_disclosure+'<div class="charity-disclaimer"><strong>How to personalize:</strong> Select the item, enter the names or wording directly on the retailer website, and confirm the spelling, size, customization method and delivery date before paying. For Hebrew spelling, confirm the exact letters and order. Custom orders are made and shipped by the retailer and may be final sale.</div>'+music_learning_section("custom-clothing","Personalized Clothing, Printed Sayings &amp; Embroidery",personalized_apparel)+music_learning_section("custom-jewelry","Monogrammed &amp; Personalized Name Jewelry",personalized_jewelry)+music_learning_section("custom-kids","Personalized Gifts for Children &amp; Families",personalized_kids)+music_learning_section("custom-judaica","Personalized Judaica, Art &amp; Custom Keepsakes",personalized_home)+'<p><a class="holiday-all" href="https://moderntribe.com/collections/personalized-gifts?aff=324" target="_blank" rel="sponsored nofollow external noopener">Browse the complete personalized gift collection &rarr;</a></p><p><a class="collection-link" href="/bulk.html">Need custom embroidered, printed or stamped gifts for a group? Explore bulk &amp; custom orders &rarr;</a></p>'+dept_end+'</section>'
page("personalized-gifts.html","Personalized Gifts &amp; Custom Keepsakes",hero("Make the gift uniquely theirs","Personalized Gifts &amp; Custom Keepsakes","Names, monograms, printed sayings, embroidery, personalized Judaica and meaningful keepsakes.")+personalized_body)

# ---- Bulk: direct retailer shopping and a no-obligation referral quote request ----
bulk_affiliates = [
    mt_card("Personalized Jewish Gifts", "For simchas, weddings, family gifts and recognition. Personalization is arranged with the seller.", "collections/personalized-gifts"),
    mt_card("Jewish Corporate &amp; Organization Gifts", "Explore gifts for employees, supporters, schools and congregations. Confirm quantity and delivery with the seller.", "collections/corporate-gifts"),
    ("Shabbos Lamps &amp; Practical Gifts", "Shop Shabbos lamps for families and gift programs. Confirm the available quantities and shipping before placing a large order.", "https://kosher-innovations.com/product-category/kosherlamp/?wpam_id=8", "Kosher Innovations", True),
]
bulk = hero("Schools, Shuls, Businesses &amp; Organizations", "Bulk &amp; Custom Orders", "Group gifts, school supplies, event favors, personalized Judaica and custom apparel.") + r"""
<section class="wrap holiday-shop">
  <div class="charity-disclaimer" style="text-align:left;max-width:900px">
    <h2 style="font:600 24px/1.35 Jost,Arial,sans-serif;color:#203f69;margin:0 0 8px">A simple way to order for your group</h2>
    <ol style="margin:0;padding-left:24px;font:400 18px/1.65 Jost,Arial,sans-serif">
      <li>Choose an existing retailer link below, or tell us what you need for a larger or more customized project.</li>
      <li>For a special quote, we look for a suitable supplier. It is an inquiry, not an order or a guarantee of availability.</li>
      <li>If a suitable supplier is available, the supplier provides your quote, artwork proofs if needed, payment instructions, delivery and return terms. You approve and pay the supplier directly.</li>
      <li>The supplier produces, packs and ships directly to your chosen destination. Bitachon Judaica does not collect deposits or hold inventory for these requests.</li>
    </ol>
    <p style="margin:10px 0 0;font-size:16px">We may earn a commission from qualifying retailer-link purchases or agreed supplier referrals. Custom-project availability, minimums, volume rates, and commission-eligible terms must be confirmed before any order; we cannot guarantee a quote or deadline.</p>
  </div>
  <nav class="gift-buttons" aria-label="Choose how to shop for groups"><a href="#bulk-quote">Request a Bulk or Custom Quote &rarr;</a><a href="#ready-to-shop">Shop Existing Retailer Collections &rarr;</a></nav>
  <h2 class="observance-title" id="ready-to-shop">Ready to Shop: Personalized &amp; Group Gifts</h2>
  """ + dept_disclosure + shop_dept_cards(bulk_affiliates) + r"""
  <h2 class="observance-title" id="bulk-quote">Request a Bulk or Custom Quote</h2>
  <p class="charity-intro">Tell us about your school, synagogue, simcha, business, class or community event. A supplier must confirm pricing, customization and fulfillment before any purchase.</p>
  <form class="form" id="bulk-quote-form" style="max-width:700px;text-align:left;padding-bottom:24px">
    <label for="bulk_name">Contact name *</label><input id="bulk_name" name="Contact name" autocomplete="name" required maxlength="120">
    <label for="bulk_email">Contact email *</label><input id="bulk_email" name="Contact email" type="email" autocomplete="email" required maxlength="200">
    <label for="bulk_org">School, Shul, Business or Organization (optional)</label><input id="bulk_org" name="Organization" autocomplete="organization" maxlength="160">
    <label for="bulk_item">What would you like to order? *</label><textarea id="bulk_item" name="Items requested" required maxlength="650" rows="4" placeholder="Examples: custom shirts, personalized kippot, gifts for teachers, flash cards, benchers, school supplies"></textarea>
    <label for="bulk_qty">Approximate quantity *</label><input id="bulk_qty" name="Estimated quantity" type="number" min="1" max="1000000" step="1" required>
    <label for="bulk_budget">Budget (optional, specify currency and per-item or total)</label><input id="bulk_budget" name="Budget" maxlength="120" placeholder="e.g. $15 each or $1,500 total">
    <label for="bulk_due">Desired delivery date (optional)</label><input id="bulk_due" name="Desired date" type="date">
    <label for="bulk_location">Delivery city, region and country *</label><input id="bulk_location" name="Delivery city and country" required maxlength="200" placeholder="City, state/province, country">
    <label for="bulk_custom">Customization and other details (optional)</label><textarea id="bulk_custom" name="Customization details" rows="4" maxlength="650" placeholder="Names, colors, logo requirements, recipient type, size range or other preferences. Do not include artwork files or private financial details here."></textarea>
    <label for="bulk_ship">Shipping preference (optional)</label><input id="bulk_ship" name="Shipping preference" maxlength="200" placeholder="One group address or individual shipments (subject to supplier availability)">
    <p style="font:400 16px/1.5 Jost,Arial,sans-serif;color:#536175">This is an inquiry only. Do not provide credit card details, banking information, or full delivery addresses. We use your information to review your inquiry; we will ask before sharing personal details with a supplier.</p>
    <div class="center"><button type="submit">Prepare Quote Request</button></div>
    <p class="alt">Review and send the prepared email from your email app. If it does not open, copy the request below and email <a href="mailto:bitachonjudaica@gmail.com?subject=Bulk%20or%20custom%20quote%20request%3A" style="color:#2B5C99">bitachonjudaica@gmail.com</a>. Nothing is charged or ordered by submitting this form.</p>
    <div id="bulk-quote-preview" hidden><label for="bulk-quote-copy">Copy your prepared quote request</label><textarea readonly id="bulk-quote-copy" rows="12"></textarea></div>
  </form>
  <p><a class="collection-link" href="/#discover-jewishness">Return to Discover Your Jewishness &rarr;</a></p>
</section>
<script>
document.getElementById("bulk-quote-form").addEventListener("submit",function(e){
  e.preventDefault();
  var form=e.currentTarget, org=document.getElementById("bulk_org").value.trim(), name=document.getElementById("bulk_name").value.trim();
  var subject="Bulk or custom quote request: "+(org||name);
  var fields=Array.from(new FormData(form)).map(function(pair){return pair[0]+": "+String(pair[1]).trim();}).join("\n");
  var body="I would like help finding a supplier for this quote request. No order is being placed.\n\n"+fields;
  document.getElementById("bulk-quote-copy").value="Subject: "+subject+"\n\n"+body;
  document.getElementById("bulk-quote-preview").hidden=false;
  location.href="mailto:bitachonjudaica@gmail.com?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body);
});
</script>
"""
page("bulk.html", "Bulk &amp; Custom Orders", bulk)
# Jewish schools: separate community giving, teacher resources and retailer shopping.
school_giving = [
    ("Chicago Torah education", "Kehillah Fund", "Support Torah education and tuition assistance in Chicago.", "5215 Old Orchard Rd, Suite 450, Skokie, IL 60077, USA", "https://kehillahfund.org/contact/", "https://kehillahfund.org/donate-now/"),
    ("Chicago area", "Hillel Torah North Suburban Day School", "Explore annual giving and learning sponsorships.", "7120 N. Laramie Ave, Skokie, IL 60077, USA", "https://hilleltorah.org/contact/", "https://hilleltorah.org/support-ht/"),
    ("Chicago area", "Akiba-Schechter Jewish Day School", "See ways to support the school and its educational programs.", "5235 S. Cornell Ave, Chicago, IL 60615, USA", "https://akibaschechter.org/contact/", "https://akibaschechter.org/support/"),
    ("Chicago area", "Solomon Schechter Day School", "Support the annual fund and educational programs.", "3210 Dundee Road, Northbrook, IL 60062, USA", "https://schechter.org/admissions/", "https://schechter.org/support-our-annual-schechter-fund/"),
    ("Inclusive education", "REACH Chicago", "Help expand access to Jewish education for children with diverse learning needs.", "3531 Madison St, Skokie, IL 60076, USA", "https://www.reachchicago.org/contact/", "https://www.reachchicago.org/donate/"),
    ("Torah education", "Torah Umesorah", "Sponsor teacher training, educational resources and school programs.", "620 Foster Avenue, Brooklyn, NY 11230, USA", "https://www.torahumesorah.org/contact", "https://www.torahumesorah.org/dedications"),
    ("Chicago Jewish education", "JUF Day School Endowments", "Learn about long-term support for participating Jewish day schools.", "30 South Wells Street, Chicago, IL 60606, USA", "https://www.juf.org/donate/juf-planned-giving/contact-us/", "https://www.juf.org/donate/juf-planned-giving/endowment-opportunities/day-school-endowments/"),
]
school_donation_cards = '<div class="charity-grid">' + ''.join(
    f'<article class="charity-card"><span class="charity-kind">{kind}</span><h2>{name}</h2><p>{description}</p><p style="font-size:16px;color:#203f69"><strong>Public office or campus:</strong><br>{address}</p><a href="{giving}" target="_blank" rel="external noopener">Visit official giving page &rarr;</a><a href="{contact}" target="_blank" rel="external noopener" style="margin-top:8px">Confirm address &amp; contact details &rarr;</a></article>'
    for kind,name,description,address,contact,giving in school_giving
) + '</div>'
donation_suggestion_form = r"""
<section aria-labelledby="add-school-title" style="max-width:880px;margin:28px auto 38px;padding:16px;border:1px solid #b8923d;border-radius:10px;background:#faf7ef">
  <h2 id="add-school-title" class="observance-title" style="text-align:center;margin-top:0">Add Your Favorite Jewish School or Charity</h2>
  <p class="charity-intro">Help other people find an organization they would like to support. Suggest a Jewish school, yeshiva, charity or community organization anywhere in the world.</p>
  <form class="form" id="school-donation-suggest" style="max-width:680px;padding:0 0 12px;text-align:left">
    <label for="don_name">Official school or organization name *</label><input id="don_name" name="Official organization name" required maxlength="200" placeholder="Organization's public name">
    <label for="don_type">Type of organization *</label><select id="don_type" name="Organization type" required style="font:400 17px Jost,Arial,sans-serif;width:100%;padding:14px;border:1px solid #d8d2c4;background:#fff;color:#203f69"><option value="">Select type</option><option>Jewish day school</option><option>Yeshiva or seminary</option><option>Preschool or Hebrew school</option><option>Charity or chesed organization</option><option>Jewish community organization</option><option>Other Jewish nonprofit</option></select>
    <label for="don_street">Public street or mailing address</label><input id="don_street" name="Public street or mailing address" maxlength="220" placeholder="Street and building or PO box">
    <label for="don_city">City or town *</label><input id="don_city" name="City" required maxlength="100">
    <label for="don_region">State / province / region</label><input id="don_region" name="Region" maxlength="100">
    <label for="don_postal">ZIP / postal code</label><input id="don_postal" name="Postal code" maxlength="25">
    <label for="don_country">Country *</label><input id="don_country" name="Country" required maxlength="100">
    <label for="don_website">Official organization website (if known)</label><input id="don_website" name="Official website" type="url" maxlength="400" placeholder="https://">
    <label for="don_link">Official donation page (if known)</label><input id="don_link" name="Official donation page" type="url" maxlength="400" placeholder="https://">
    <label for="don_contact">Public office or development contact (optional)</label><input id="don_contact" name="Public organization contact" maxlength="200" placeholder="Official email or telephone">
    <label for="don_purpose">What does this organization support? (optional)</label><textarea id="don_purpose" name="Purpose or notes" maxlength="600" rows="4" placeholder="Examples: tuition assistance, school supplies, Jewish education, help for families"></textarea>
    <p style="font:400 16px/1.5 Jost,Arial,sans-serif;color:#536175">Enter only public organizational information. Do not provide donor names, private home addresses, bank details or payment information. We verify public information and official donation links before adding a listing. No donation is made here.</p>
    <div class="center"><button type="submit">Prepare My Suggestion</button></div>
    <p class="alt">Your email app opens with the suggestion ready to review and send. If it does not open, copy the prepared message and send it to <a href="mailto:bitachonjudaica@gmail.com?subject=Donation%20directory%20suggestion%3A" style="color:#2B5C99">bitachonjudaica@gmail.com</a>.</p>
    <div id="don-preview" hidden><label for="don-copy">Copy your prepared suggestion</label><textarea id="don-copy" rows="12" readonly></textarea></div>
  </form>
</section>
<script>
document.getElementById("school-donation-suggest").addEventListener("submit",function(e){
 e.preventDefault();
 var name=document.getElementById("don_name").value.trim();
 var subject="Donation directory suggestion: "+name;
 var fields=Array.from(new FormData(e.currentTarget)).map(function(pair){return pair[0]+": "+String(pair[1]).trim();}).join("\n");
 var body="Please review this suggested Jewish school or charitable organization for the public giving directory.\n\n"+fields;
 document.getElementById("don-copy").value="Subject: "+subject+"\n\n"+body;
 document.getElementById("don-preview").hidden=false;
 location.href="mailto:bitachonjudaica@gmail.com?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body);
});
</script>
"""
school_uniforms = [
    direct_card("French Toast — Find Your School", "Search by school and shop approved uniforms if your school participates.", "https://www.frenchtoast.com/shop-by-school", "French Toast"),
    direct_card("Lands' End School Uniforms", "Compare shirts, polos, skirts, pants, sweaters and footwear. Check school-specific uniform and modesty requirements.", "https://www.landsend.com/shop/school-uniform/S-ytp", "Lands' End"),
]
school_supplies = [
    direct_card("School Supplies, Backpacks &amp; Notebooks", "Class supplies, writing materials, backpacks, folders and teacher packs.", "https://www.officedepot.com/l/school-supplies", "Office Depot"),
    direct_card("Classroom Furniture &amp; Equipment", "Chairs, desks, cubbies, whiteboards and equipment for classroom spaces.", "https://www.schooloutfitters.com/products", "School Outfitters"),
    direct_card("Classroom Supply Lists", "Compare everyday essentials by grade and follow your teacher's supply list.", "https://www.officedepot.com/l/back-to-school-supply-list", "Office Depot"),
]
teacher_ideas = [
    ("Preschool through high school", "Walder Education", "Explore holiday lessons, study aids, projects and educator support from preschool through high school.", "https://waldereducation.org/"),
    ("Preschool &amp; early grades", "PJ Library Educator Center", "Book-based learning, Jewish values activities and classroom ideas.", "https://pjlibrary.org/beyond-books/educators-center"),
    ("All ages", "Jewish Holiday Teaching Ideas", "Discover activities and programs that teachers can adapt to different ages.", "https://pjlibrary.org/beyond-books/educators-center/holiday-programs"),
    ("Elementary through high school", "Torah Umesorah Teacher Resources", "Find educational resource centers, teacher guides, curriculum and professional development.", "https://www.torahumesorah.org/services-teacher"),
    ("Middle &amp; high school", "Teach with Sefaria", "Use the digital library and educator tools for source-based Torah learning and classroom discussion.", "https://www.sefaria.org/educators"),
    ("All grades", "Walder Education Professional Development", "Explore educator workshops and support for reaching students with different learning needs.", "https://waldereducation.org/professional-development-2/"),
]
teacher_purchase = [
    direct_card("Jewish School &amp; Yeshiva Supplies", "Classroom teaching aids, arts and crafts, stickers, games and Torah resources.", "https://yeshivasupplies.com/", "Yeshiva Supplies"),
    direct_card("Alef-Beis &amp; Rashi Learning Materials", "Hebrew letters, script, nekudos, posters and practice tools.", "https://yeshivasupplies.com/aleph-bais-learning-materials/", "Yeshiva Supplies"),
    direct_card("Brachos, Middos &amp; Mitzvos", "Cards, classroom tools and resources for teaching Jewish living.", "https://yeshivasupplies.com/brochos-middos-mitzvos/", "Yeshiva Supplies"),
    direct_card("Jewish Holidays Classroom Supplies", "Shabbos and Yom Tov crafts, teaching aids and classroom displays.", "https://yeshivasupplies.com/shabbos-holidays/", "Yeshiva Supplies"),
    direct_card("Jewish Classroom Posters", "Find classroom charts and educational posters for Hebrew and Jewish topics.", "https://www.tjssc.com/jewish-israeli-classroom-posters/", "Benny's Educational Toys"),
    direct_card("Teacher Classroom Supplies &amp; Learning Aids", "Classroom organization, manipulatives, display stands and other teacher materials.", "https://www.schooloutfitters.com/products/c/teacher-classroom-supplies", "School Outfitters"),
    direct_card("Chumash with Rashi", "Choose grade-appropriate editions for older students or classroom libraries.", "https://korenpub.com/collections/humash-rashi", "Koren Publishers"),
    mt_card("Jewish Books for Children &amp; Families", "Explore age-appropriate books for read-alouds and classroom libraries.", "collections/jewish-books"),
    mt_card("Jewish Toys, Games &amp; Crafts", "Explore hands-on learning and activities for younger students.", "collections/toys-and-crafts"),
]
schools_body = """<section class="wrap charity-directory"><p class="charity-intro">A resource for Jewish schools, teachers, administrators and parents, from preschool through high school and beyond.</p>
<nav class="gift-buttons" aria-label="School and teacher sections"><a href="#school-giving">Donate to Jewish Schools</a><a href="#school-uniforms">School Uniforms</a><a href="#school-supplies">School Supplies</a><a href="#teacher-ideas">Teacher Ideas &amp; Lesson Resources</a><a href="#teacher-shop">Buy Teaching Materials</a><a href="/bulk.html">Bulk &amp; Custom School Orders</a></nav>
<h2 id="school-giving" class="observance-title">Support Jewish Schools &amp; Torah Education</h2>
<p class="charity-disclaimer">Give directly through the organizations' own official pages. Bitachon Judaica does not collect donations, receive a commission, or imply that these schools endorse us. Consult your Rav about maaser and the recipient about any tax receipt. Public office and campus addresses are for identification; check directly with the organization before mailing any contribution.</p>
<nav class="gift-buttons" aria-label="Suggest a school or charity"><a href="#add-school-title">Add Your Favorite Jewish School or Charity &rarr;</a></nav>
""" + school_donation_cards + donation_suggestion_form + """
<h2 id="school-uniforms" class="observance-title">School Uniforms &amp; Dress Codes</h2>
<p class="charity-intro">Choose the right uniform for your school's particular requirements, including length, neckline, color and logo. External retailer sites may display models; follow your own shmiras einayim standards.</p>
""" + dept_disclosure + shop_dept_cards(school_uniforms) + """
<p><a class="collection-link" href="/bulk.html#bulk-quote">Request a group uniform or custom school-logo quote &rarr;</a></p>
<h2 id="school-supplies" class="observance-title">School Supplies, Equipment &amp; Classroom Essentials</h2>
""" + shop_dept_cards(school_supplies) + """
<h2 id="teacher-ideas" class="observance-title">Teacher Ideas &amp; Lesson Resources</h2>
<div class="charity-disclaimer" style="text-align:left;max-width:900px"><strong>Ideas by age and grade:</strong><ul style="padding-left:24px;font-size:17px;line-height:1.6;margin:8px 0 0"><li><strong>Preschool:</strong> story time, Alef-Beis letter recognition, songs, sensory activities and kindness charts.</li><li><strong>Grades K–2:</strong> Hebrew flash cards, brachos matching, Shabbos and Yom Tov role-play, illustrated Torah stories.</li><li><strong>Grades 3–5:</strong> Chumash vocabulary, holiday timelines, mitzvah journals and group projects.</li><li><strong>Grades 6–8:</strong> guided text studies, middos discussion, Hebrew conversation, source-based activities and research.</li><li><strong>Grades 9–12:</strong> Tanach and Gemara study, Jewish thought, halacha cases, thoughtful debate and independent projects.</li><li><strong>Adult &amp; special learning:</strong> adapt materials to ability, language, sensory needs and learning goals. Collaborate with educators and specialists.</li></ul></div>
""" + resource_grid(teacher_ideas, "Explore teaching resources") + """
<p class="charity-disclaimer">Independent educator resources; use each provider's own website and permissions. Choose materials consistent with your school's curriculum and hashkafa.</p>
<h2 id="teacher-shop" class="observance-title">Teachers: Buy Teaching Materials for All Ages</h2>
<nav class="gift-buttons" aria-label="Learning and classroom tools"><a href="/shop-flash-cards.html">Buy Jewish Flash Cards</a><a href="/jewish-learning.html">Jewish Educational Materials</a><a href="/books.html">Seforim &amp; Jewish Books</a><a href="/jewish-flash-cards.html">Free Interactive Flash Cards</a><a href="/jewish-listening.html">Listen &amp; Learn Hebrew &amp; Prayers</a><a href="/bulk.html#bulk-quote">Request a Classroom or School Quote</a></nav>
""" + dept_disclosure + shop_dept_cards(teacher_purchase) + """
<p class="charity-disclaimer">For special school orders, the supplier must confirm quantity, customization, payment, shipment and returns. No inventory or manual fulfillment is offered by Bitachon Judaica.</p>
<p><a class="collection-link" href="/#discover-jewishness">Return to Discover Your Jewishness &rarr;</a></p></section>"""
page("jewish-schools.html", "Jewish Schools &amp; Teachers", hero("For educators, families and schools", "Jewish Schools &amp; Teachers", "Donate, find school uniforms and supplies, explore lesson ideas and shop teaching materials for all ages.") + schools_body)


# ---- Shipping ----
ship = hero("Help", "Shipping &amp; Returns") + """
<div class="prose">
  <h2>Shipping</h2>
  <p>For affiliate purchases and supplier-fulfilled bulk or custom orders, the retailer or supplier you pay provides shipping, tracking, delivery timing and return policies. Check those terms with the seller before ordering. For any separately arranged handmade item sold directly by Bitachon Judaica, confirm shipping destination, preparation time and tracking with us before paying.</p>
  <h2>Handmade, one of a kind</h2>
  <p>For our separately arranged handmade items, small variations are part of the beauty of handcrafted work and are not defects. Each piece is unique.</p>
  <h2>Returns</h2>
  <p>For independent retailer orders, contact the seller according to its return, cancellation and damage policies. For items purchased directly from Bitachon Judaica, report damage to us within seven days so we can help.</p>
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






















