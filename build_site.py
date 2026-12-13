#!/usr/bin/env python3
"""Builds the Phase 1 static site for Wine Capital of India.

Every page is written from the data in this file, so shared parts (header,
footer, sources) stay identical across pages.
"""
import json
import os

OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://nice777art.github.io/winecapitalofindia/"
PENDING = "Information not yet verified"
CHECKED = "December 2026"

# Sources: label, URL. Keys are used by the pages below.
S = {
    "incredible": ("Incredible India: Nashik wine tasting", "https://www.incredibleindia.org/content/incredible-india-v2/en/destinations/nashik/wine-tasting.html"),
    "decanter": ("Decanter: The rise of India's Sula Vineyards", "https://www.decanter.com/premium/straight-to-the-source-the-rise-of-indias-sula-vineyards-536542/"),
    "wiki": ("Wikipedia: Nashik valley wine", "https://en.wikipedia.org/wiki/Nashik_valley_wine"),
    "sula": ("Sula Vineyards official website", "https://sulavineyards.com/"),
    "grover": ("Grover Zampa: Nashik vineyard visit page", "https://www.groverzampa.in/visit-us/nashik-vineyards/"),
    "york": ("NashikCity: York Winery", "https://nashikcity.in/vineyards/york-winery"),
    "thrill": ("Thrillophilia: Soma Vine Village tour listing (third-party, not confirmed with the winery)", "https://www.thrillophilia.com/tours/wine-tour-and-villa-stay-at-soma-vine-village"),
}

NAV = [
    ("index.html", "Home"),
    ("history.html", "History"),
    ("regions.html", "Regions"),
    ("wineries.html", "Wineries"),
    ("tourism.html", "Tourism"),
    ("grapes.html", "Grapes"),
    ("knowledge.html", "Knowledge"),
    ("about.html", "About"),
]

FOOTER_EXPLORE = [
    ("history.html", "History"),
    ("regions.html", "Explore wine regions"),
    ("wineries.html", "Wineries"),
    ("tourism.html", "Wine tourism and itineraries"),
    ("grapes.html", "Grape varieties"),
    ("grape-to-glass.html", "Grape to glass"),
    ("farmers.html", "Farmers and agriculture"),
    ("knowledge.html", "Wine knowledge"),
]

FOOTER_INFO = [
    ("about.html", "About and editorial policy"),
    ("privacy.html", "Privacy"),
    ("terms.html", "Terms, age and disclaimer"),
]


# ---------- Shared parts ----------

def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def pending(text=None):
    return f'<span class="pending">{text or PENDING}</span>'


def sources_block(keys):
    items = "".join(f'<li><a href="{S[k][1]}" rel="noopener">{S[k][0]}</a></li>' for k in keys)
    return (
        '<section class="section section--panel"><div class="wrap">'
        '<p class="sources"><strong>Sources</strong></p>'
        f'<ul class="sources-list sources">{items}</ul>'
        '</div></section>'
    )


def header(active):
    links = []
    for href, label in NAV:
        current = ' aria-current="page"' if href == active else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    return (
        '<header class="site-header"><div class="wrap header-inner">'
        '<a class="brand" href="index.html">Wine Capital of India</a>'
        '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>'
        f'<nav id="site-nav" class="nav" aria-label="Main">{"".join(links)}</nav>'
        '</div></header>'
    )


def footer():
    explore = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in FOOTER_EXPLORE)
    info = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in FOOTER_INFO)
    return (
        '<footer class="site-footer"><div class="wrap">'
        '<div class="footer-grid">'
        '<div><p class="footer-brand">Wine Capital of India</p>'
        '<p class="footer-tagline">India\'s Wine Story. Rooted in Nashik.</p>'
        '<p>Nashik, Maharashtra, India</p></div>'
        f'<nav aria-label="Explore"><p class="footer-title">Explore</p><ul class="footer-links">{explore}</ul></nav>'
        f'<nav aria-label="Information"><p class="footer-title">Information</p><ul class="footer-links">{info}</ul>'
        '<p class="footer-title" style="margin-top:1.5rem">Contact</p>'
        '<p>A public contact address has not been set up yet.</p></nav>'
        '</div>'
        '<p class="footer-note">Details on this site are checked against the sources listed on each page. '
        f'Where a detail is not yet verified, the page says "{PENDING}".</p>'
        '<p class="copyright">&copy; 2026 Wine Capital of India. Information only: this site does not sell wine or alcohol.</p>'
        '</div></footer>'
    )


def head(title, desc, path, ld=None):
    ld_tag = ""
    if ld:
        ld_tag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <script>document.documentElement.classList.add("js");</script>
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{BASE}{path}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{BASE}{path}">
  <meta name="theme-color" content="#4a1024">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
  <script src="script.js" defer></script>
  {ld_tag}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""


def page(path, title, desc, active, body, ld=None):
    html_text = head(title, desc, path, ld)
    html_text += header(active)
    html_text += f'\n<main id="main">\n{body}\n</main>\n'
    html_text += footer()
    html_text += "\n</body>\n</html>\n"
    return html_text


def page_head(title, lede, crumbs=None):
    crumb_html = ""
    if crumbs:
        parts = [f'<a href="{h}">{t}</a>' for h, t in crumbs]
        crumb_html = f'<p class="crumbs">{" / ".join(parts)}</p>'
    return (
        '<section class="page-head"><div class="wrap">'
        f'{crumb_html}<h1>{title}</h1><p class="lede">{lede}</p>'
        '</div></section>'
    )


def hero_svg():
    vp_x, vp_y = 320, 345
    out = ['<svg class="hero-art" viewBox="0 0 640 560" aria-hidden="true" focusable="false">']
    out.append('<circle cx="320" cy="300" r="118" fill="#c8a46b"/>')
    out.append('<path d="M0 330 C90 270 170 300 250 280 S430 250 520 290 S600 300 640 280 L640 560 L0 560 Z" fill="#741c35"/>')
    out.append('<path d="M0 380 C100 340 200 360 300 345 S480 330 640 370 L640 560 L0 560 Z" fill="#243d32"/>')
    row_ends = [-420, -240, -60, 120, 300, 480, 660, 840, 1020]
    out.append('<g fill="none" stroke="#3d5f4d" stroke-width="2.5">')
    for x in row_ends:
        out.append(f'<path d="M{vp_x} {vp_y} L{x} 560"/>')
    out.append('</g>')
    out.append('<g fill="none" stroke="#3d5f4d" stroke-width="2" opacity="0.85">')
    for y in (392, 428, 472, 522):
        out.append(f'<path d="M0 {y} Q320 {y - 10} 640 {y}"/>')
    out.append('</g>')
    out.append('<g fill="#c8a46b">')
    for x_end in (-60, 120, 300, 480, 660):
        for t in (0.42, 0.62, 0.8):
            x = vp_x + t * (x_end - vp_x)
            y = vp_y + t * (560 - vp_y)
            out.append(f'<circle cx="{x - 4:.1f}" cy="{y:.1f}" r="3"/>')
            out.append(f'<circle cx="{x + 4:.1f}" cy="{y:.1f}" r="3"/>')
            out.append(f'<circle cx="{x:.1f}" cy="{y + 6:.1f}" r="3"/>')
    out.append('</g></svg>')
    return "".join(out)


# ---------- Pages ----------

def home():
    body = f"""
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap">
    <div>
      <h1 id="hero-title" class="rise">THE WINE CAPITAL OF INDIA</h1>
      <p class="lede rise">Where India's Wine Story Comes Alive.</p>
      <p class="location rise">Nashik, Maharashtra, India.</p>
      <div class="actions rise">
        <a class="button" href="regions.html">Explore Wine Country</a>
        <a class="button button--ghost" href="wineries.html">Discover the Vineyards</a>
      </div>
    </div>
    {hero_svg()}
  </div>
</section>

<section class="section reveal" aria-labelledby="story-title">
  <div class="wrap split">
    <h2 id="story-title">More Than a Destination. A Legacy in Every Grape.</h2>
    <div>
      <p class="lede-block">Grapes have been grown in Nashik since the 1950s. The first commercial wine under the Sula name reached the market in March 2000, and the district's wine industry has grown from there.</p>
      <p>The vineyards sit on hills between 610 and 730 metres (2,000 to 2,400 feet), on red laterite soil that drains well. Wine tourism has grown alongside production, with tasting rooms, estate tours and stays now drawing visitors.</p>
      <p><a class="text-link" href="history.html">Read the history of Nashik wine</a></p>
    </div>
  </div>
</section>

<section class="section section--forest reveal" aria-labelledby="regions-title">
  <div class="wrap">
    <h2 id="regions-title">Discover wine country</h2>
    <p>Four areas of Nashik district are described here so far. Travel times are from our sources and are approximate.</p>
    <ul class="ledger">
      <li><p class="key">20 minutes west</p><div><h3>Gangapur Dam</h3><p>Home to Sula Vineyards, York Winery and Soma Vine Village, according to Incredible India.</p></div></li>
      <li><p class="key">About 1 hour north</p><div><h3>Dindori</h3><p>Sula's own history notes that many of its best vineyards are in nearby Dindori.</p></div></li>
      <li><p class="key">About 45 minutes</p><div><h3>Sanjegaon</h3><p>The address of Grover Zampa's winery, in Igatpuri taluka.</p></div></li>
      <li><p class="key">About 1 hour east</p><div><h3>Vinchur</h3><p>Incredible India describes a vineyard tour here, at the Wine Information Center.</p></div></li>
    </ul>
    <p style="margin-top:1.5rem"><a class="text-link" href="regions.html">See the regions in full</a></p>
  </div>
</section>

<section class="section reveal" aria-labelledby="wineries-title">
  <div class="wrap split">
    <h2 id="wineries-title">Wineries with checked details</h2>
    <div>
      <p>Sula Vineyards, Grover Zampa and York Winery each have their visiting details checked against their own website or a named listing. Soma Vine Village is still being verified.</p>
      <p>Where a detail has not been confirmed, the page says so rather than guessing.</p>
      <p><a class="text-link" href="wineries.html">Browse the winery directory</a></p>
    </div>
  </div>
</section>

<section class="cta reveal" aria-labelledby="journey-title">
  <div class="wrap">
    <h2 id="journey-title">From grape to glass</h2>
    <p>Ten steps take a vine's fruit to a bottle on a shelf. The guide explains each one in plain language.</p>
    <div class="actions">
      <a class="button" href="grape-to-glass.html">Read the ten steps</a>
      <a class="button button--ghost" href="grapes.html">Meet the grape varieties</a>
    </div>
  </div>
</section>

<section class="section reveal" aria-labelledby="plan-title">
  <div class="wrap split">
    <h2 id="plan-title">Plan the trip</h2>
    <div>
      <p>Opening times and tour details change. Confirm them with each winery before you travel. Our itineraries use the places we have checked and give approximate travel times.</p>
      <p><a class="text-link" href="tourism.html">See the itineraries</a></p>
    </div>
  </div>
</section>

<p class="wrap pending" style="padding-bottom:2rem;font-size:0.92rem">The artwork on this page is original illustration, not photography.</p>
"""
    ld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "Wine Capital of India",
        "url": BASE,
        "description": "A guide to Nashik, Maharashtra: its wine history, regions, wineries, grape varieties and wine tourism.",
        "inLanguage": "en",
    }
    return page("index.html", "Wine Capital of India | Nashik wine country",
                "A guide to Nashik, Maharashtra, often called India's wine capital: its history, regions, wineries, grapes and wine tourism.",
                "index.html", body, ld)


def history():
    body = page_head(
        "A timeline of Nashik wine",
        "The dates below come from the sources listed. Where two sources disagree, both are shown.",
        crumbs=[("index.html", "Home"), ("history.html", "History")],
    ) + f"""
<section class="section">
  <div class="wrap">
    <ol class="ledger" style="list-style:none;padding-left:0">
      <li class="reveal"><p class="key">1950s</p><div><h3>Grapes as a horticultural crop</h3><p>Grapes have existed in Nashik as a horticultural crop since the 1950s, according to the district gazetteer cited in the Wikipedia article on Nashik wine.</p></div></li>
      <li class="reveal"><p class="key">1987</p><div><h3>A co-operative winery</h3><p>Madhavrao More set up a co-operative winery, Pimpane Co-operative Ltd, to make wine from table grapes.</p></div></li>
      <li class="reveal"><p class="key">1996 or 1997</p><div><h3>The first imported vines</h3><p>Rajeev Samant planted imported grape varieties on his family's land in Nashik. Wikipedia gives 1996 for the planting. Sula's history, in Decanter, says the first Sauvignon Blanc and Chenin Blanc vines went in during 1997. Kerry Damskey, a winemaker from Sonoma Valley, advised on winemaking.</p></div></li>
      <li class="reveal"><p class="key">1999</p><div><h3>The first small harvest</h3><p>Sula's first small harvest was crushed in 1999, before the winery roof was finished, according to Decanter.</p></div></li>
      <li class="reveal"><p class="key">March 2000</p><div><h3>The first commercial wine</h3><p>The first wine was marketed in March 2000 under the Sula trade name, according to Wikipedia.</p></div></li>
      <li class="reveal"><p class="key">Early 2000s</p><div><h3>Tax and tourism rules</h3><p>Rajeev Samant persuaded the authorities to cut state taxes on wine to zero, and lobbied to change Maharashtra's wine tourism rules, according to Decanter. The article gives no exact year.</p></div></li>
      <li class="reveal"><p class="key">Late 2022</p><div><h3>Listed on a stock exchange</h3><p>Sula was listed on the National Stock Exchange of India, according to Decanter.</p></div></li>
    </ol>
    <div class="note">
      <p><strong>Sources differ on one date.</strong> Decanter's article says the first vines were planted in 1997, and also says the start was "at the beginning of the century". Wikipedia gives 1996. We show both dates until a primary source settles it.</p>
    </div>
  </div>
</section>
{sources_block(["wiki", "decanter"])}
"""
    return page("history.html", "History of Nashik wine | Wine Capital of India",
                "A dated timeline of Nashik's wine history, from grapes grown in the 1950s to the first commercial wine in 2000.",
                "history.html", body)


def regions():
    body = page_head(
        "Explore wine regions",
        "Nashik's grape-growing areas, with the distances our sources give. Travel times are approximate, so check your route before you leave.",
        crumbs=[("index.html", "Home"), ("regions.html", "Regions")],
    ) + f"""
<section class="section">
  <div class="wrap">
    <ul class="ledger">
      <li class="reveal"><p class="key">About 20 minutes west of Nashik city</p><div><h3>Gangapur Dam</h3><p>Incredible India places Sula Vineyards, Soma Vine Village and York Winery at Gangapur Dam. York Winery overlooks the Gangapur Dam backwaters, according to NashikCity.</p><p><a class="text-link" href="wineries.html">Wineries in this area</a></p></div></li>
      <li class="reveal"><p class="key">About 1 hour north of Nashik city</p><div><h3>Dindori</h3><p>Sula's history says many of its best vineyards are in nearby Dindori. Sula's Dindori nursery is also where trial plantings are made, according to Decanter.</p></div></li>
      <li class="reveal"><p class="key">About 45 minutes from Nashik city</p><div><h3>Sanjegaon</h3><p>Grover Zampa's winery is at Gat No. 967/1026, Sanjegaon, Taluka Igatpuri, Nashik 422402, according to the winery's website.</p><p><a class="text-link" href="winery-grover-zampa.html">Grover Zampa details</a></p></div></li>
      <li class="reveal"><p class="key">About 1 hour east of Nashik city</p><div><h3>Vinchur</h3><p>Incredible India describes a vineyard tour at the Wine Information Center in Vinchur, and says its wine collection is among the finest in India.</p></div></li>
    </ul>
    <div class="note">
      <p><strong>Not yet added.</strong> Niphad and other grape-growing areas will be added once we have verified details for them.</p>
      <p><strong>Map.</strong> An interactive map needs a map service key, which has not been set up yet. {pending("Map: not yet available")}</p>
    </div>
  </div>
</section>
{sources_block(["incredible", "decanter", "grover", "york", "wiki"])}
"""
    return page("regions.html", "Wine regions of Nashik | Wine Capital of India",
                "The grape-growing areas of Nashik district: Gangapur Dam, Dindori, Sanjegaon and Vinchur, with approximate travel times.",
                "regions.html", body)


WINERY_ROWS = [
    # slug, name, area key, visits key, area text, visit summary, search terms
    ("winery-sula-vineyards", "Sula Vineyards", "gangapur", "listed",
     "Gangapur-Savargaon Road, Nashik",
     "Tours and tastings are listed on the website. Stays are offered on the estate.",
     "sula vineyards gangapur savargaon road nashik"),
    ("winery-grover-zampa", "Grover Zampa", "sanjegaon", "listed",
     "Sanjegaon, Igatpuri taluka, Nashik",
     "Guided tours run at 10:30 am, 2:30 pm and 4:00 pm.",
     "grover zampa sanjegaon igatpuri nashik"),
    ("winery-york-winery", "York Winery", "gangapur", "listed",
     "Gangavarhe Village, Gangapur-Savargaon Road, Satpur, Nashik",
     "Weekday hours 11:00 am to 6:30 pm, weekends 11:00 am to 7:30 pm.",
     "york winery gangapur gangavarhe satpur nashik"),
    ("winery-soma-vine-village", "Soma Vine Village", "gangapur", "pending",
     "Gangapur Dam area, Nashik",
     "Visiting details are not yet verified.",
     "soma vine village gangapur dam nashik"),
]


def wineries():
    rows = []
    for slug, name, area, visits, area_text, summary, search in WINERY_ROWS:
        rows.append(
            f'<li class="reveal" data-filter-item data-area="{area}" data-visits="{visits}" data-search="{search}">'
            f'<p class="key"><a href="{slug}.html">{name}</a></p>'
            f'<div><p>{area_text}.</p><p>{summary}</p>'
            f'<p><a class="text-link" href="{slug}.html">View {name} details</a></p></div></li>'
        )
    body = page_head(
        "Wineries in Nashik",
        "A directory of Nashik wineries. Where a visiting detail has not been confirmed, the page says so.",
        crumbs=[("index.html", "Home"), ("wineries.html", "Wineries")],
    ) + f"""
<section class="section">
  <div class="wrap" data-filter-root>
    <div class="note">
      <p><strong>Sources differ on the total.</strong> Incredible India says Nashik has more than 30 working wineries. The Wikipedia article on Nashik wine gives 52 wineries in operation. We show neither number as a fact until it is checked.</p>
    </div>
    <div class="toolbar">
      <div class="search">
        <label for="winery-search">Search by name or area</label>
        <input id="winery-search" type="search" data-filter-search placeholder="For example: Sula or Sanjegaon" autocomplete="off">
      </div>
      <fieldset class="filter-group" data-filter-group="area">
        <legend>Area</legend>
        <button class="chip" type="button" data-value="all" aria-pressed="true">All areas</button>
        <button class="chip" type="button" data-value="gangapur" aria-pressed="false">Gangapur Dam area</button>
        <button class="chip" type="button" data-value="sanjegaon" aria-pressed="false">Sanjegaon</button>
      </fieldset>
      <fieldset class="filter-group" data-filter-group="visits">
        <legend>Visiting details</legend>
        <button class="chip" type="button" data-value="all" aria-pressed="true">All wineries</button>
        <button class="chip" type="button" data-value="listed" aria-pressed="false">Visits listed</button>
        <button class="chip" type="button" data-value="pending" aria-pressed="false">Not yet verified</button>
      </fieldset>
    </div>
    <p class="result-count" data-filter-count aria-live="polite"></p>
    <ul class="ledger">
      {"".join(rows)}
    </ul>
    <p class="empty-state" data-filter-empty hidden>No wineries match these filters. Clear the search or choose "All".</p>
  </div>
</section>
{sources_block(["incredible", "wiki"])}
"""
    return page("wineries.html", "Wineries in Nashik | Wine Capital of India",
                "A directory of Nashik wineries, with location, area and visiting details checked against their own websites and named sources.",
                "wineries.html", body)


def fact(label, value):
    return f"<div><dt>{label}</dt><dd>{value}</dd></div>"


def winery_page(slug, name, intro, location, visiting, about, wines, contact, keys, ld):
    loc = "".join(fact(l, v) for l, v in location)
    vis = "".join(fact(l, v) for l, v in visiting)
    body = page_head(
        name,
        intro,
        crumbs=[("index.html", "Home"), ("wineries.html", "Wineries"), (f"{slug}.html", name)],
    ) + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <h2>Location</h2>
      <dl class="facts">{loc}</dl>
    </div>
    <div>
      <h2>Visiting</h2>
      <dl class="facts">{vis}</dl>
    </div>
  </div>
</section>
<section class="section section--panel">
  <div class="wrap split">
    <div>
      <h2>About</h2>
      {about}
    </div>
    <div>
      <h2>Wines and grapes</h2>
      {wines}
      <h2 style="margin-top:2.5rem">Contact</h2>
      {contact}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="crumbs">Last checked: {CHECKED}. Details are checked against the sources below. Opening hours and tour times change, so confirm with the winery before you travel.</p>
    <p><a class="text-link" href="wineries.html">Back to the winery directory</a></p>
  </div>
</section>
{sources_block(keys)}
"""
    return page(f"{slug}.html", f"{name} | Wineries in Nashik",
                intro, "wineries.html", body, ld)


def winery_pages():
    pages = {}

    # Sula Vineyards: details from the official website and Decanter
    pages["winery-sula-vineyards.html"] = winery_page(
        "winery-sula-vineyards", "Sula Vineyards",
        "Sula Vineyards is one of the best-known wineries in Nashik, with its estate on the Gangapur-Savargaon Road.",
        location=[
            ("Address", "Gat 36/2, Govardhan Village, Gangapur-Savargaon Road, Nashik, Maharashtra 422222"),
            ("Area", "Gangapur Dam area, about 20 minutes from Nashik city (Incredible India)"),
            ("Map", pending("Map link not yet added")),
        ],
        visiting=[
            ("Tours and tastings", "Listed on the website as enquiry options. Prices are not shown."),
            ("Hours", "The website shows 10 am to 7 pm beside its phone numbers. These may be enquiry hours rather than visiting hours, so confirm first."),
            ("Dining", "Dining is listed as an enquiry option."),
            ("Stays", "The website lists The Source, Beyond by Sula and The Haven under Nashik."),
            ("Booking", "Contact the winery by phone."),
        ],
        about="""<p>Sula was founded by Rajeev Samant, who is its founder and CEO, and was named after his mother, Sulabha. The first vines went in on land his father owned in Nashik. The first small harvest was crushed in 1999, according to Decanter.</p>
<p>Sula's website says many of its best vineyards are in nearby Dindori.</p>
<div class="note"><p><strong>Sources differ on the first planting.</strong> Decanter gives 1997 for the first Sauvignon Blanc and Chenin Blanc vines. Wikipedia gives 1996 for the planting by Rajeev Samant.</p></div>""",
        wines="""<p>The website names these wines:</p>
<ul><li>White: Sauvignon Blanc, Chardonnay, Viognier, Chenin Blanc, Riesling</li>
<li>Red: Cabernet Sauvignon, Syrah, Zinfandel, Shiraz</li>
<li>Rosé, sparkling and canned wines are also listed on the website.</li></ul>""",
        contact="""<dl class="facts"><div><dt>Phone</dt><dd>+91 9970090010</dd></div><div><dt>Website</dt><dd><a href="https://sulavineyards.com/">sulavineyards.com</a></dd></div><div><dt>Email</dt><dd>Not confirmed</dd></div></dl>""",
        keys=["sula", "decanter", "incredible", "wiki"],
        ld={
            "@context": "https://schema.org",
            "@type": "Winery",
            "name": "Sula Vineyards",
            "url": "https://sulavineyards.com/",
            "telephone": "+91 9970090010",
            "address": {"@type": "PostalAddress", "streetAddress": "Gat 36/2, Govardhan Village, Gangapur-Savargaon Road",
                        "addressLocality": "Nashik", "addressRegion": "Maharashtra", "postalCode": "422222", "addressCountry": "IN"},
        },
    )

    # Grover Zampa: details from the winery's own visit page
    pages["winery-grover-zampa.html"] = winery_page(
        "winery-grover-zampa", "Grover Zampa",
        "Grover Zampa's Nashik winery at Sanjegaon offers guided tours, tastings and private bookings, according to its website.",
        location=[
            ("Address", "Gat No. 967/1026, Sanjegaon, Taluka Igatpuri, Nashik 422402"),
            ("Area", "Sanjegaon, about 45 minutes from Nashik city (Incredible India)"),
            ("Map", "The winery suggests searching for 'Grover Zampa Vineyard' on GPS."),
        ],
        visiting=[
            ("Guided tour", "Three times a day, at 10:30 am, 2:30 pm and 4:00 pm. It covers a vineyard visit, a winery tour of red, white, rosé and sparkling production, and the barrel room."),
            ("Tasting", "Five or seven wines, lasting about 45 to 90 minutes."),
            ("Lunch", "Needs a prior reservation. It is served after the tasting, and the winery has no in-house pantry."),
            ("Accommodation", "Not provided by the winery. The website suggests Ibis, The Gateway Hotel Nasik and Lily Sarovar Portico."),
            ("Bookings", "By phone, 10:00 am to 5:30 pm, Monday to Sunday. Private and corporate bookings are offered."),
        ],
        about="""<p>The winery's website describes its tours, tastings and lunch arrangements in detail. It does not give a founding year or history for the Nashik winery, so that section is not yet verified.</p>
<p>The website mentions a lounge called La Reserve, where wine can be bought with a 10% discount on Grover Zampa wines.</p>""",
        wines=f"""<p>The website describes red, white, rosé and sparkling wines but does not name the grape varieties grown in Nashik. {pending()}</p>""",
        contact="""<dl class="facts"><div><dt>Phone</dt><dd>+91 8805 000 822</dd></div><div><dt>Website</dt><dd><a href="https://www.groverzampa.in/">groverzampa.in</a></dd></div><div><dt>Email</dt><dd>Not listed on the visit page</dd></div></dl>""",
        keys=["grover", "incredible"],
        ld={
            "@context": "https://schema.org",
            "@type": "Winery",
            "name": "Grover Zampa",
            "url": "https://www.groverzampa.in/",
            "telephone": "+91 8805 000 822",
            "address": {"@type": "PostalAddress", "streetAddress": "Gat No. 967/1026, Sanjegaon",
                        "addressLocality": "Taluka Igatpuri, Nashik", "postalCode": "422402", "addressRegion": "Maharashtra", "addressCountry": "IN"},
        },
    )

    # York Winery: details from NashikCity (a third-party listing)
    pages["winery-york-winery.html"] = winery_page(
        "winery-york-winery", "York Winery",
        "York Winery's tasting room overlooks the Gangapur Dam backwaters, about 20 minutes from Nashik city.",
        location=[
            ("Address", "15/2, Gangapur-Savargaon Road, Gangavarhe Village, Satpur, Nashik 422222"),
            ("Area", "About 20 minutes from Nashik city, overlooking the Gangapur Dam backwaters (NashikCity)"),
            ("Map", pending("Map link not yet added")),
        ],
        visiting=[
            ("Hours", "Weekdays 11:00 am to 6:30 pm. Weekends 11:00 am to 7:30 pm. Source: NashikCity, a third-party listing."),
            ("Tasting charges", "Not listed. NashikCity says there is no general entry fee and that tasting prices should be asked from the winery."),
            ("Tours", "Tasting experiences are listed on NashikCity. Confirm the details with the winery."),
            ("Stays and dining", pending()),
        ],
        about=f"""<p>York Winery is listed among the popular wineries at Gangapur Dam by Incredible India. Its history, founding year and founders: {pending()}.</p>""",
        wines=f"""<p>Grape varieties and wine styles made at York Winery {pending()}.</p>""",
        contact=f"""<dl class="facts"><div><dt>Phone</dt><dd>{pending()}</dd></div><div><dt>Website</dt><dd>{pending()}</dd></div><div><dt>Email</dt><dd>{pending()}</dd></div></dl>""",
        keys=["york", "incredible"],
        ld={
            "@context": "https://schema.org",
            "@type": "Winery",
            "name": "York Winery",
            "address": {"@type": "PostalAddress", "streetAddress": "15/2, Gangapur-Savargaon Road, Gangavarhe Village",
                        "addressLocality": "Satpur, Nashik", "postalCode": "422222", "addressRegion": "Maharashtra", "addressCountry": "IN"},
        },
    )

    # Soma Vine Village: little verified so far
    pages["winery-soma-vine-village.html"] = winery_page(
        "winery-soma-vine-village", "Soma Vine Village",
        "Soma Vine Village is one of the three wineries that Incredible India lists at Gangapur Dam. Most of its details are still being verified.",
        location=[
            ("Address", pending()),
            ("Area", "Gangapur Dam area, Nashik (Incredible India)"),
            ("Map", pending("Map link not yet added")),
        ],
        visiting=[
            ("Tours and tastings", pending()),
            ("Hours", pending()),
            ("Dining and stays", pending()),
            ("Booking", pending()),
        ],
        about=f"""<p>Incredible India names Soma among the most popular wineries at Gangapur Dam, along with Sula and York.</p>
<p>We found third-party tour and villa listings for Soma Vine Village, but we have not confirmed them with the winery, so they are not used here. History and founders {pending()}.</p>""",
        wines=f"""<p>Wines and grape varieties {pending()}.</p>""",
        contact=f"""<dl class="facts"><div><dt>Phone</dt><dd>{pending()}</dd></div><div><dt>Website</dt><dd>{pending()}</dd></div></dl>""",
        keys=["incredible", "thrill"],
        ld={
            "@context": "https://schema.org",
            "@type": "Winery",
            "name": "Soma Vine Village",
        },
    )
    return pages


def tourism():
    body = page_head(
        "Plan a visit",
        "Itineraries built from the places we have checked. Travel times are approximate, and opening times change, so confirm before you go.",
        crumbs=[("index.html", "Home"), ("tourism.html", "Tourism")],
    ) + """
<section class="section">
  <div class="wrap">
    <h2>What you can do</h2>
    <ul class="ledger">
      <li class="reveal"><p class="key">Vineyard tours</p><div><p>Sula, Grover Zampa and York Winery list tours or tastings on their websites or in listings.</p></div></li>
      <li class="reveal"><p class="key">Estate stays</p><div><p>Sula lists The Source, Beyond by Sula and The Haven under Nashik. Grover Zampa does not offer rooms but suggests nearby hotels.</p></div></li>
      <li class="reveal"><p class="key">Lunch and dining</p><div><p>Sula lists dining as an enquiry option. Grover Zampa's lunch needs a reservation and is served after the tasting.</p></div></li>
      <li class="reveal"><p class="key">Scenic places</p><div><p>The Gangapur Dam backwaters, seen from York Winery.</p></div></li>
      <li class="reveal"><p class="key">Restaurants, culture, festivals, photography</p><div><p>""" + PENDING + """.</p></div></li>
    </ul>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap">
    <h2>Sample itineraries</h2>
    <p>Each route uses checked places only. Travel times are taken from Incredible India and NashikCity, and the drive can take longer at weekends.</p>

    <h3>One day: Gangapur Dam wineries</h3>
    <ul class="ledger">
      <li class="reveal"><p class="key">Morning</p><div><h3>Sula Vineyards</h3><p>Gangapur-Savargaon Road. Tours and tastings are listed on the website, so confirm times before you arrive.</p></div></li>
      <li class="reveal"><p class="key">Afternoon</p><div><h3>York Winery</h3><p>On the same road. Weekday hours are 11:00 am to 6:30 pm.</p></div></li>
    </ul>

    <h3>Weekend vineyard escape</h3>
    <ul class="ledger">
      <li class="reveal"><p class="key">Day 1</p><div><h3>Gangapur Dam</h3><p>Follow the one-day route above, then stay overnight nearby.</p></div></li>
      <li class="reveal"><p class="key">Day 2</p><div><h3>Sanjegaon and Dindori</h3><p>Book the Grover Zampa tour for 10:30 am, 2:30 pm or 4:00 pm, and reserve lunch in advance. Dindori is about an hour north of Nashik city, and many of Sula's best vineyards are there.</p></div></li>
    </ul>

    <h3>Three days: heritage and vineyards</h3>
    <ul class="ledger">
      <li class="reveal"><p class="key">Days 1 and 2</p><div><p>The weekend escape above.</p></div></li>
      <li class="reveal"><p class="key">Day 3</p><div><h3>Vinchur and Nashik city</h3><p>Vinchur is about an hour east of Nashik city. Incredible India describes a vineyard tour at the Wine Information Center there. The heritage stops in Nashik city """ + PENDING + """.</p></div></li>
    </ul>

    <div class="note">
      <p><strong>Soma Vine Village</strong> is not in the itineraries yet, because its visiting details are """ + PENDING + """.</p>
    </div>
  </div>
</section>
""" + sources_block(["incredible", "grover", "york", "sula"])
    return page("tourism.html", "Plan a visit to Nashik wine country | Wine Capital of India",
                "Sample itineraries for Nashik's wine country, using checked wineries and approximate travel times from Gangapur Dam, Sanjegaon, Dindori and Vinchur.",
                "tourism.html", body)


GRAPES = [
    ("Chenin Blanc", "White",
     "Loire Valley, France.",
     "High natural acidity. Can be made dry, off-dry or sparkling.",
     "Adapts to many climates, but can be vigorous in the vineyard.",
     "Quince, apple, honeyed notes and citrus, depending on style.",
     "Sula planted Chenin Blanc vines in 1997, according to Decanter, and lists a Chenin Blanc on its website. Incredible India suggests it as a wine to enjoy in the vineyards."),
    ("Sauvignon Blanc", "White",
     "Bordeaux and the Loire Valley, France.",
     "Aromatic, with high acidity and a light body.",
     "Ripens early. Suited to cool and moderate climates, and grown in warmer places too.",
     "Green herbs, citrus and gooseberry. Warmer climates can bring out tropical fruit.",
     "Sula planted Sauvignon Blanc in 1997, according to Decanter, and lists it on its website."),
    ("Chardonnay", "White",
     "Burgundy, France.",
     "Versatile. Can be crisp and light, or rich, with or without oak.",
     "Adaptable, but sensitive to heat and to the timing of harvest.",
     "Apple and citrus. Oak ageing adds vanilla and toasted notes.",
     "Sula lists Chardonnay on its website. Decanter says Chardonnay was harder to get right in Nashik."),
    ("Riesling", "White",
     "Germany, along the Rhine and Mosel rivers. Also grown in Alsace, France.",
     "High acidity and strong aroma. Made dry or sweet.",
     "Likes cool conditions and a long, slow ripening season.",
     "Lime, green apple and floral notes. With age, it can develop a honeyed or petrol-like character.",
     "Sula lists Riesling on its website."),
    ("Shiraz or Syrah", "Red",
     "Rhône Valley, France, for Syrah. The name Shiraz is used in Australia.",
     "Deep colour and firm tannins. Can be spicy.",
     "Ripens well in warm, sunny conditions.",
     "Dark fruit, black pepper and smoky notes.",
     "Sula lists both Shiraz and Syrah on its website."),
    ("Cabernet Sauvignon", "Red",
     "Bordeaux, France.",
     "Structured, with firm tannins and good ageing potential.",
     "Thick skins make it sturdy. Needs warm conditions to ripen fully.",
     "Blackcurrant and cedar. Cooler years can bring green pepper notes.",
     "Sula lists Cabernet Sauvignon on its website. Decanter says Cabernet is now mostly grown in southern Maharashtra."),
    ("Merlot", "Red",
     "Bordeaux, France.",
     "Softer tannins than Cabernet Sauvignon, with a plummy character.",
     "Ripens earlier than Cabernet Sauvignon.",
     "Plum, cherry and, in some wines, chocolate.",
     "The Wikipedia article on Nashik wine lists Merlot as a Nashik red. Decanter says Merlot was harder to get right."),
    ("Zinfandel", "Red",
     "Its family is linked to Crljenak Kaštelanski from Croatia. It is widely grown in California.",
     "Bold, ripe and often high in alcohol.",
     "Ripens unevenly on the same vine, so growers pick carefully.",
     "Blackberry, jam and spice.",
     "Sula lists Zinfandel on its website, including a rosé."),
    ("Tempranillo", "Red",
     "Spain, especially Rioja and Ribera del Duero.",
     "Medium to full body, with moderate acidity.",
     "Early-ripening. Likes warm, dry days and cooler nights.",
     "Cherry, plum and, with age, leather and tobacco.",
     "Decanter reports Tempranillo trials at Sula's Dindori nursery. The Wikipedia article on Nashik wine also lists it."),
]


def grapes():
    blocks = []
    for name, colour, origin, character, growing, flavour, nashik in GRAPES:
        blocks.append(f"""
<article class="variety reveal">
  <div>
    <h3>{name}</h3>
    <p class="colour">{colour} grape</p>
  </div>
  <dl>
    <dt>Origin (general)</dt><dd>{origin}</dd>
    <dt>Characteristics (general)</dt><dd>{character}</dd>
    <dt>Growing conditions (general)</dt><dd>{growing}</dd>
    <dt>Flavour profile (general)</dt><dd>{flavour}</dd>
    <dt>In Nashik</dt><dd>{nashik}</dd>
  </dl>
</article>""")
    body = page_head(
        "Grape varieties",
        "Nine grape varieties. The general information about each grape is kept separate from what our sources say about Nashik.",
        crumbs=[("index.html", "Home"), ("grapes.html", "Grapes")],
    ) + f"""
<section class="section">
  <div class="wrap">
    <div class="note">
      <p><strong>How to read this page.</strong> Lines marked (general) describe the grape in general. Wine styles vary by winemaker and climate. The line marked "In Nashik" is taken from the sources listed below.</p>
    </div>
    {"".join(blocks)}
  </div>
</section>
{sources_block(["sula", "decanter", "wiki", "incredible"])}
"""
    return page("grapes.html", "Grape varieties | Wine Capital of India",
                "Nine grape varieties grown for wine, with general information about each one and what the sources say about Nashik.",
                "grapes.html", body)


STEPS = [
    ("Vineyard preparation", "The ground is prepared, and rows are planned for drainage, sunlight and irrigation before the vines go in."),
    ("Grape cultivation", "Vines are pruned, shoots are trained along wires, and water and nutrients are managed through the growing season."),
    ("Harvesting", "Grapes are picked when sugar, acidity and flavour are in balance. Picking can be done by hand or by machine."),
    ("Sorting", "Damaged or unripe bunches and leaves are removed, so only sound fruit goes into the winery."),
    ("Crushing", "Grapes are crushed or pressed to release their juice. For red wine, the juice stays in contact with the skins."),
    ("Fermentation", "Yeast turns the sugar in the juice into alcohol. Temperature is controlled to shape the flavour."),
    ("Ageing", "Wine rests in tanks or in oak barrels, which can add texture and flavour. Some wines age for months, others for years."),
    ("Bottling", "The wine is filtered or fined as needed, then bottled."),
    ("Packaging", "Labels, capsules and cartons are applied, with the information the law requires."),
    ("Distribution", "Bottles are shipped to shops, restaurants and visitors. Sales must follow the licences and age rules where the wine is sold."),
]


def grape_to_glass():
    items = "".join(f'<li><div><h3>{t}</h3><p>{d}</p></div></li>' for t, d in STEPS)
    # Each li needs its heading and text inside a div so the counter sits on the li.
    body = page_head(
        "From grape to glass",
        "Ten steps, from vineyard to bottle. Wineries differ in method, so treat this as a general outline. As you scroll, the step in view is highlighted.",
        crumbs=[("index.html", "Home"), ("grape-to-glass.html", "Grape to glass")],
    ) + f"""
<section class="section">
  <div class="wrap">
    <ol class="steps">{items}</ol>
  </div>
</section>
"""
    return page("grape-to-glass.html", "From grape to glass | Wine Capital of India",
                "The ten steps from vineyard preparation to distribution, explained in plain language for beginners and students.",
                "grape-to-glass.html", body)


GLOSSARY = [
    ("Acidity", "The sharp, fresh quality in wine. High acidity tastes crisp; low acidity tastes softer."),
    ("Ageing", "Resting wine so its flavours develop, in tanks or barrels, before it is bottled or released."),
    ("Barrel", "A wooden cask, usually oak, used to ferment or age wine."),
    ("Blend", "A wine made from more than one grape variety."),
    ("Body", "How full or heavy a wine feels in the mouth."),
    ("Brut", "A dry style of sparkling wine."),
    ("Bud break", "The point in spring when new shoots emerge from a dormant vine."),
    ("Cuvée", "A particular batch or blend of wine, often used for sparkling wine."),
    ("Fermentation", "The process in which yeast turns sugar into alcohol."),
    ("Finish", "How long the flavour lasts after a wine is swallowed."),
    ("Harvest", "The picking of grapes for winemaking."),
    ("Laterite soil", "A red, iron-rich soil that drains well. It is found in parts of Nashik's hills."),
    ("Nose", "The aroma of a wine, judged by smelling it."),
    ("Pruning", "Cutting back a vine in the dry season so it grows fresh fruiting wood."),
    ("Rosé", "A pink wine, made by brief contact between the juice and red grape skins, or by blending."),
    ("Tannin", "A compound from grape skins, seeds and oak. It gives dryness and grip, especially in red wine."),
    ("Terroir", "The combined influence of soil, climate, slope and farming on a wine's character."),
    ("Varietal", "A wine named after the grape variety it is mainly made from."),
    ("Veraison", "The stage when grapes begin to change colour and soften."),
    ("Vintage", "The year the grapes were harvested."),
]


def knowledge():
    rows = []
    for term, definition in GLOSSARY:
        search = f"{term} {definition}".lower()
        rows.append(
            f'<li class="reveal" data-filter-item data-search="{esc(search)}">'
            f'<p class="key">{term}</p><p>{definition}</p></li>'
        )
    body = page_head(
        "Wine knowledge",
        "A glossary of wine terms, written for this site. Search for a term, or browse the list.",
        crumbs=[("index.html", "Home"), ("knowledge.html", "Knowledge")],
    ) + f"""
<section class="section">
  <div class="wrap" data-filter-root>
    <div class="toolbar">
      <div class="search">
        <label for="term-search">Search the glossary</label>
        <input id="term-search" type="search" data-filter-search placeholder="For example: tannin" autocomplete="off">
      </div>
    </div>
    <p class="result-count" data-filter-count aria-live="polite"></p>
    <ul class="ledger">{"".join(rows)}</ul>
    <p class="empty-state" data-filter-empty hidden>No terms match that search.</p>
  </div>
</section>
<section class="section section--panel">
  <div class="wrap split">
    <div>
      <h2>Further reading on this site</h2>
    </div>
    <div>
      <p><a class="text-link" href="grape-to-glass.html">From grape to glass</a> explains the process in ten steps.</p>
      <p><a class="text-link" href="grapes.html">Grape varieties</a> describes nine grapes, with notes on Nashik.</p>
      <p><a class="text-link" href="history.html">History</a> gives the dates behind Nashik's wine industry.</p>
    </div>
  </div>
</section>
"""
    return page("knowledge.html", "Wine knowledge and glossary | Wine Capital of India",
                "A searchable glossary of wine terms, from acidity and tannin to terroir and veraison.",
                "knowledge.html", body)


def farmers():
    body = page_head(
        "Farmers and agriculture",
        "The people who grow the grapes are central to this story. Interviews with farmers will be added only with their consent.",
        crumbs=[("index.html", "Home"), ("farmers.html", "Farmers and agriculture")],
    ) + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <h2>Grapes before wine</h2>
    </div>
    <div>
      <p>Grapes have grown in Nashik since the 1950s as a horticultural crop. Thompson Seedless, a table grape, is still grown alongside the wine varieties, according to the Wikipedia article on Nashik wine.</p>
    </div>
  </div>
</section>

<section class="section section--forest">
  <div class="wrap">
    <h2>The land in figures</h2>
    <ul class="stats">
      <li><span class="figure">8,000</span><span class="label">acres under wine grapes in Nashik district</span></li>
      <li><span class="figure">180,000</span><span class="label">acres under grape cultivation of all kinds</span></li>
      <li><span class="figure">2,000 to 2,400</span><span class="label">feet (610 to 730 metres) above sea level, on the hills</span></li>
    </ul>
    <div class="note">
      <p>These figures come from the Wikipedia article on Nashik wine, which does not give the year of the data. Check them against an official agricultural source before you rely on them.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div>
      <h2>Soil and terrain</h2>
    </div>
    <div>
      <p>The vineyards are on hills with red laterite soil, which drains well. Good drainage matters for vines in a wet season, and the hills give the rows a clear slope for water to run off.</p>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap split">
    <div>
      <h2>Harvest and seasons</h2>
    </div>
    <div>
      <p>Month-by-month harvest timing in Nashik {pending()}. Harvest dates depend on the season and the variety, so they should come from local growers.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div>
      <h2>Farmer interviews</h2>
    </div>
    <div>
      <p class="pending">Not yet published. We will publish a farmer's words only with their consent, and after they have approved the text.</p>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap split">
    <div>
      <h2>Challenges and sustainable farming</h2>
    </div>
    <div>
      <p>{pending()}. This section will cover the practical challenges growers face and the farming methods they use, based on their own accounts and reliable research.</p>
    </div>
  </div>
</section>
{sources_block(["wiki"])}
"""
    return page("farmers.html", "Farmers and agriculture in Nashik | Wine Capital of India",
                "How grapes are grown in Nashik: the land, the figures from the sources, and the farmers whose stories will be added with consent.",
                "farmers.html", body)


def about():
    body = page_head(
        "About this site",
        "To bring Nashik's wine heritage, people, places, culture and industry to the world through one clear, checked guide.",
        crumbs=[("index.html", "Home"), ("about.html", "About")],
    ) + """
<section class="section">
  <div class="wrap split">
    <div><h2>What this site is</h2></div>
    <div>
      <p>This is an information and discovery guide to Nashik's wine country. It covers the history, regions, wineries, grape varieties, wine tourism and the people who grow the grapes.</p>
      <p>It is not a shop. The site does not sell wine or alcohol, and it does not take orders or arrange delivery.</p>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap split">
    <div><h2>Editorial policy</h2></div>
    <div>
      <p>Every fact is checked against a named source, and the source is listed at the foot of each page. Where sources disagree, we show both versions and say so.</p>
      <p>If a detail cannot be confirmed, the page says "Information not yet verified" rather than filling the gap with a guess.</p>
      <p>We do not invent awards, rankings, reviews, prices, availability or recommendations.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div><h2>Corrections</h2></div>
    <div>
      <p>If you find an error, please tell us and we will check it against a source. A public contact address has not been set up yet, so corrections cannot be sent by email at the moment.</p>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap split">
    <div><h2>Our commitments</h2></div>
    <div>
      <p>Original text is written for this site, unless a source is named. Illustrations on this site are original artwork, not photographs. Photographs will be added only where we have the right to use them.</p>
    </div>
  </div>
</section>
"""
    return page("about.html", "About this site | Wine Capital of India",
                "About the Wine Capital of India guide: what it covers, how facts are checked, and how to report a correction.",
                "about.html", body)


def privacy():
    body = page_head(
        "Privacy",
        "A plain account of what this site collects and what it does not.",
        crumbs=[("index.html", "Home"), ("privacy.html", "Privacy")],
    ) + """
<section class="section">
  <div class="wrap">
    <h2>What we collect</h2>
    <p>This site has no accounts, no sign-up forms and no database, so it does not collect personal details from visitors.</p>
    <h2 style="margin-top:2.5rem">Analytics and cookies</h2>
    <p>No analytics tool has been added. The site does not set tracking cookies.</p>
    <h2 style="margin-top:2.5rem">Third-party services</h2>
    <p>The page fonts are loaded from Google Fonts, so Google may log the request for them. Links to winery websites take you to third-party sites, which have their own privacy policies.</p>
    <h2 style="margin-top:2.5rem">Changes</h2>
    <p>If forms or analytics are added later, this page will be updated before they go live.</p>
  </div>
</section>
"""
    return page("privacy.html", "Privacy | Wine Capital of India",
                "How the Wine Capital of India guide handles visitor information, cookies and third-party services.",
                "about.html", body)


def terms():
    body = page_head(
        "Terms, age and disclaimer",
        "Please read this before using the site or planning a visit.",
        crumbs=[("index.html", "Home"), ("terms.html", "Terms")],
    ) + """
<section class="section">
  <div class="wrap">
    <h2>Information only</h2>
    <p>The site is for information and discovery. Nothing on it is a recommendation to buy, drink or visit anywhere.</p>

    <h2 style="margin-top:2.5rem">Age and alcohol</h2>
    <p>This site does not sell alcohol and does not offer ordering or delivery. Legal drinking age differs between states and countries. Check the law where you are before drinking or visiting a tasting room.</p>
    <p>Please drink responsibly. Do not drink and drive, and drink water between tastings.</p>

    <h2 style="margin-top:2.5rem">Visits</h2>
    <p>Opening hours, tour times and prices change. Confirm them with the winery before you travel.</p>

    <h2 style="margin-top:2.5rem">Accuracy</h2>
    <p>We check details against the sources listed on each page. Where a detail is not yet verified, the page says so. Even so, information can become out of date, so please check before you rely on it.</p>

    <h2 style="margin-top:2.5rem">Third-party links</h2>
    <p>We link to winery and tourism sites that we do not control. We are not responsible for their content.</p>

    <h2 style="margin-top:2.5rem">Advertising</h2>
    <p>There are no paid placements on the site at the moment. If that changes, we will label them clearly.</p>

    <h2 style="margin-top:2.5rem">Content</h2>
    <p>Text on this site is original unless a source is named. Please ask before reusing it.</p>
  </div>
</section>
"""
    return page("terms.html", "Terms, age and disclaimer | Wine Capital of India",
                "Terms of use, the age and responsible drinking notice, and the disclaimer for the Wine Capital of India guide.",
                "about.html", body)


def not_found():
    body = page_head(
        "This page could not be found",
        "The address may have changed, or the page may have moved. Start again from the home page.",
    ) + """
<section class="section">
  <div class="wrap">
    <div class="actions" style="margin-top:0">
      <a class="button button--dark" href="index.html">Go to the home page</a>
      <a class="button button--dark" href="wineries.html">Browse the wineries</a>
    </div>
  </div>
</section>
"""
    return page("404.html", "Page not found | Wine Capital of India",
                "This page could not be found.", "", body).replace(
        '<meta name="viewport"', '<meta name="robots" content="noindex">\n  <meta name="viewport"', 1)


def main():
    os.makedirs(OUT, exist_ok=True)
    pages = {
        "index.html": home(),
        "history.html": history(),
        "regions.html": regions(),
        "wineries.html": wineries(),
        "tourism.html": tourism(),
        "grapes.html": grapes(),
        "grape-to-glass.html": grape_to_glass(),
        "knowledge.html": knowledge(),
        "farmers.html": farmers(),
        "about.html": about(),
        "privacy.html": privacy(),
        "terms.html": terms(),
        "404.html": not_found(),
    }
    pages.update(winery_pages())

    for name, text in pages.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(text)

    # Remove pages from the first version that no longer exist
    old = os.path.join(OUT, "visit.html")
    if os.path.exists(old):
        os.remove(old)

    # Sitemap lists every public page (not 404)
    public = [n for n in pages if n != "404.html"]
    priority = {"index.html": "1.0", "wineries.html": "0.9", "regions.html": "0.8", "tourism.html": "0.8"}
    urls = []
    for n in sorted(public):
        p = priority.get(n, "0.7" if n.startswith("winery-") else "0.6")
        loc = BASE + n if n != "index.html" else BASE
        urls.append(f"  <url>\n    <loc>{loc}</loc>\n    <priority>{p}</priority>\n  </url>")
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(sitemap)

    robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n"
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)

    print(f"Wrote {len(pages)} pages, sitemap with {len(public)} URLs")


if __name__ == "__main__":
    main()
