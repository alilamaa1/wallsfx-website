#!/usr/bin/env python3
"""Assemble the static pages from _src/pages/*.html + the shared layout below.

The site itself needs no build step: the generated .html files in the repo root are
what gets hosted. Run this only after editing a page in _src/pages or the layout:

    python3 _src/build.py

Each page file starts with a JSON header comment, e.g.
    <!--{"title": "...", "description": "...", "nav": "about", "out": "about.html"}-->
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import details  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src" / "pages"

# Change this when the site moves to its own domain (e.g. https://wallsfx.com/).
SITE_URL = "https://alilamaa1.github.io/wallsfx-website/"

# Where "Open Account" and "Log in" go. Swap for the client-portal URLs once they exist.
OPEN_ACCOUNT_URL = "contact.html?topic=open-account#form"
LOGIN_URL = "contact.html?topic=existing-client#form"

NAV = [
    ("home", "index.html", "Home"),
    ("about", "about.html", "About"),
    ("careers", "careers.html", "Careers"),
    ("blog", "blog.html", "Blog"),
    ("contact", "contact.html", "Contact"),
]

ICONS = {
    "chev": '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M6 3.5L10.5 8 6 12.5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "search": '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="9" cy="9" r="5.5" stroke="currentColor" stroke-width="1.7"/><path d="M13.2 13.2L17 17" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "close": '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "arrow": '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "check": '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M4 10.5l4 4 8-9" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3l7 3v6c0 4.4-3 7.7-7 9-4-1.3-7-4.6-7-9V6l7-3z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9 12l2 2 4-4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "user": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="8" r="4" stroke="currentColor" stroke-width="1.6"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "chip": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="2" stroke="currentColor" stroke-width="1.6"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "chart": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M3 20h18" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M4 15l5-5 4 3 7-8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "target": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="5" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/></svg>',
    "scale": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3v18M5 21h14M4 7h16M7 7l-3 7a3 3 0 006 0L7 7zM17 7l-3 7a3 3 0 006 0l-3-7z" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "spark": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" stroke="currentColor" stroke-width="1.6"/><path d="M3 7l9 6 9-6" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0119 9.5C19 14.8 12 21 12 21z" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="9.5" r="2.5" stroke="currentColor" stroke-width="1.6"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/><path d="M12 7v5l3 2" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "info": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/><path d="M12 11v6M12 7.5v.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z" stroke="currentColor" stroke-width="1.6"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2V5z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M4 19a2 2 0 012-2h13" stroke="currentColor" stroke-width="1.6"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5" stroke="currentColor" stroke-width="1.7"/><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.7"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 3c.3 2.2 1.6 3.6 3.9 3.8v3c-1.4.1-2.7-.3-3.9-1.1v6.1c0 3.9-3.7 6.4-7.2 5-3.3-1.3-4-5.9-1.2-8.1 1-.8 2.3-1.1 3.6-1v3.1c-.5-.1-1-.1-1.5.1-1.4.5-1.6 2.5-.3 3.2 1.2.7 2.9-.1 3-1.7V3h3.6z"/></svg>',
}

SOCIALS = [
    ("Facebook", "https://www.facebook.com/profile.php?id=61555575014213", "facebook"),
    ("Instagram", "https://www.instagram.com/walls.fx", "instagram"),
    ("TikTok", "https://www.tiktok.com/@walls.fx", "tiktok"),
]

RISK_WARNING = """<p><strong>Risk warning:</strong> Trading foreign exchange, contracts for difference (CFDs) and other leveraged products carries a high level of risk and may not be suitable for all investors. Leverage magnifies both gains and losses, and you can lose more than your initial deposit. Before you trade, consider your objectives, financial situation, level of experience and appetite for risk, and seek independent advice if you are unsure. Past performance is not a reliable indicator of future results. Read our <a href="risk-disclosure.html">Risk Disclosure</a> in full before opening an account.</p>
<p><strong>Regulation:</strong> <span class="ph">[PLACEHOLDER: legal entity name, company registration number, regulator and licence number]</span></p>
<p><strong>Restricted regions:</strong> The information on this site is not directed at residents of any country or jurisdiction where its distribution or use would be contrary to local law or regulation. <span class="ph">[PLACEHOLDER: list of restricted jurisdictions]</span></p>
<p>Prices shown on this website are illustrative only and are not live market data.</p>"""


def icon(m):
    return ICONS[m.group(1)]


CUR = ' aria-current="page"'


def header(active):
    links = "\n".join(
        f'          <li><a href="{href}"{CUR if key == active else ""}>{label}</a></li>'
        for key, href, label in NAV
    )
    dlinks = "\n".join(
        f'      <li><a class="drawer__link" href="{href}"{CUR if key == active else ""}>{label}<span class="chev" aria-hidden="true">{ICONS["chev"]}</span></a></li>'
        for key, href, label in NAV
    )
    socials = "".join(
        f'<a href="{url}" target="_blank" rel="noopener" aria-label="WallsFX on {name} (opens in a new tab)">{ICONS[ic]}</a>'
        for name, url, ic in SOCIALS
    )
    return f"""<a class="skip-link" href="#main">Skip to content</a>

<header class="nav">
  <div class="container nav__inner">
    <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Open menu"><span></span></button>
    <a class="brand" href="index.html" aria-label="WallsFX home">
      <picture><source srcset="assets/img/logo.webp" type="image/webp"><img class="brand__logo" src="assets/img/logo.png" alt="" width="476" height="132"></picture>
    </a>
    <nav class="nav__main" aria-label="Main">
      <ul class="nav__links" data-glide>
        <li class="glide__pill" aria-hidden="true"></li>
{links}
      </ul>
    </nav>
    <div class="nav__actions">
      <div class="search" data-search>
        <button class="search__btn" type="button" aria-label="Search the site" aria-expanded="false" aria-controls="search-panel">{ICONS["search"]}</button>
        <div class="search__panel" id="search-panel" role="search">
          <label class="sr-only" for="search-input">Search WallsFX</label>
          <input class="search__input" id="search-input" type="search" placeholder="Search markets, pages, help" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="search-results" aria-autocomplete="list">
          <ul class="search__results" id="search-results" role="listbox"></ul>
        </div>
      </div>
      <a class="nav__login" href="{LOGIN_URL}">Log in</a>
      <a class="btn btn--primary btn--sm" href="{OPEN_ACCOUNT_URL}" data-magnetic>Open Account</a>
    </div>
  </div>
</header>

<div class="drawer" id="drawer" aria-label="Menu" role="dialog" aria-modal="true">
  <div class="drawer__backdrop" data-close></div>
  <div class="drawer__panel">
    <div class="drawer__head">
      <span class="brand" role="img" aria-label="WallsFX"><picture><source srcset="assets/img/logo.webp" type="image/webp"><img class="brand__logo" src="assets/img/logo.png" alt="" width="476" height="132"></picture></span>
      <button class="drawer__close" type="button" data-close aria-label="Close menu">{ICONS["close"]}</button>
    </div>
    <div class="search search--drawer" data-search data-open>
      <div class="search__panel" role="search">
        <label class="sr-only" for="drawer-search">Search WallsFX</label>
        <span class="search__icon" aria-hidden="true">{ICONS["search"]}</span>
        <input class="search__input" id="drawer-search" type="search" placeholder="Search" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="drawer-results" aria-autocomplete="list">
        <ul class="search__results" id="drawer-results" role="listbox"></ul>
      </div>
    </div>
    <nav aria-label="Mobile">
      <ul class="drawer__links">
{dlinks}
      </ul>
    </nav>
    <div class="drawer__cta">
      <a class="btn btn--primary" href="{OPEN_ACCOUNT_URL}">Open Account</a>
      <a class="btn btn--ghost" href="{LOGIN_URL}">Log in</a>
    </div>
    <div class="drawer__foot">
      <a href="tel:+96178878232">+961 78 878 232</a>
      <a href="mailto:customerservice@wallsfx.com">customerservice@wallsfx.com</a>
      <div class="socials">{socials}</div>
    </div>
  </div>
</div>
"""


def sticky_bar():
    return f"""<nav class="sticky-cta" aria-label="Get started">
  <a class="btn btn--ghost btn--sm" href="{LOGIN_URL}">Log in</a>
  <a class="btn btn--primary btn--sm" href="{OPEN_ACCOUNT_URL}">Open Account</a>
</nav>
"""


def footer():
    socials = "\n".join(
        f'        <a href="{url}" target="_blank" rel="noopener" aria-label="WallsFX on {name} (opens in a new tab)">{ICONS[ic]}</a>'
        for name, url, ic in SOCIALS
    )
    return f"""<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div class="footer__about">
        <a class="brand brand--footer" href="index.html" aria-label="WallsFX home"><picture><source srcset="assets/img/logo.webp" type="image/webp"><img class="brand__logo" src="assets/img/logo.png" alt="" width="476" height="132"></picture></a>
        <p>Your premier financial partner in navigating global markets. Forex, stocks, commodities and indices from one account.</p>
        <div class="socials">
{socials}
        </div>
      </div>
      <div>
        <h2>Company</h2>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="careers.html">Careers</a></li>
          <li><a href="blog.html">Blog</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h2>Markets</h2>
        <ul>
          <li><a href="index.html#markets">Forex</a></li>
          <li><a href="index.html#markets">Stocks</a></li>
          <li><a href="index.html#markets">Commodities</a></li>
          <li><a href="index.html#markets">Indices</a></li>
        </ul>
      </div>
      <div class="footer__contact">
        <h2>Contact</h2>
        <ul>
          <li><a href="mailto:customerservice@wallsfx.com">customerservice@wallsfx.com</a></li>
          <li><a href="tel:+96178878232">+961 78 878 232</a></li>
          <li>London · Beirut · Baalbek</li>
        </ul>
      </div>
    </div>
    <div class="risk" role="note" aria-label="Risk warning">
{RISK_WARNING}
    </div>
    <div class="footer__bottom">
      <span>© <span data-year>2026</span> WallsFX. All rights reserved.</span>
      <nav class="footer__legal" aria-label="Legal">
        <a href="privacy.html">Privacy Policy</a>
        <a href="terms.html">Terms &amp; Conditions</a>
        <a href="risk-disclosure.html">Risk Disclosure</a>
      </nav>
    </div>
  </div>
</footer>
"""


def asset_version():
    import hashlib
    h = hashlib.sha1()
    for f in ["assets/css/style.css", "assets/js/main.js"]:
        h.update((ROOT / f).read_bytes())
    return h.hexdigest()[:8]


def page(meta, body):
    v = asset_version()
    title = meta["title"]
    desc = meta["description"]
    out = meta["out"]
    url = SITE_URL + ("" if out == "index.html" else out)
    body_class = "page-home" if out == "index.html" else "page-sub"
    robots = '\n<meta name="robots" content="noindex">' if meta.get("noindex") else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">{robots}
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0e11">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WallsFX">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Inter+Tight:wght@500;600;700&amp;display=swap">
<link rel="stylesheet" href="assets/css/style.css?v={v}">
<script>document.documentElement.classList.add("js")</script>
{meta.get("head", "")}</head>
<body class="{body_class}">
{header(meta.get("nav"))}
<main id="main">
{body}
</main>

{footer()}
{sticky_bar()}
<script src="assets/js/search-index.js?v={v}" defer></script>
<script src="assets/js/main.js?v={v}" defer></script>
</body>
</html>
"""


def expand(body):
    body = re.sub(r"\{\{cards:(\w+)(?::([\w ]+))?\}\}",
                  lambda m: "\n".join(details.card(d, (" " + m.group(2)) if m.group(2) else "") for d in details.by_group(m.group(1))), body)
    body = body.replace("{{OPEN_ACCOUNT_URL}}", OPEN_ACCOUNT_URL).replace("{{LOGIN_URL}}", LOGIN_URL)
    body = body.replace("{{RISK_WARNING}}", RISK_WARNING)
    return re.sub(r"\{\{icon:(\w+)\}\}", icon, body)


def main():
    sources = [f.read_text() for f in sorted(SRC.glob("*.html"))] + [details.render(d) for d in details.DETAILS]
    index = []
    for text in sources:
        m = re.match(r"<!--(\{.*?\})-->\n", text, re.S)
        meta = json.loads(m.group(1))
        body = expand(text[m.end():])
        (ROOT / meta["out"]).write_text(page(meta, body))
        if not meta.get("noindex"):
            index.append({"t": meta["title"].split(" | ")[0], "d": meta["description"], "u": meta["out"]})
        print("wrote", meta["out"])
    extra = [
        {"t": "How it works: register, fund, trade", "d": "Open an account in three steps.", "u": "index.html#how-it-works"},
        {"t": "Our offices", "d": "London, Beirut and Baalbek addresses and maps.", "u": "index.html#presence"},
        {"t": "Open roles", "d": "Current job openings at WallsFX.", "u": "careers.html#roles"},
        {"t": "Regulation and client protection", "d": "Licensing, client funds and complaints.", "u": "about.html#regulation"},
        {"t": "Open an account", "d": "Start your application with WallsFX.", "u": OPEN_ACCOUNT_URL},
    ]
    (ROOT / "assets/js/search-index.js").write_text(
        "/* Generated by _src/build.py */\nwindow.WFX_INDEX = " + json.dumps(index + extra, ensure_ascii=False) + ";\n")


# ---------------------------------------------------------------------------
# Preview variants: full copies of the site in a subfolder with a different accent.
# They are noindex'd so search engines only see the main site.
GOLD = {
        "#1fe08f": "#d9b45a", "#12b872": "#b8913c", "#3cf0a3": "#ecc979", "#8ff5c6": "#f3dfa8",
        "#03140b": "#1a1204", "#17402e": "#3d3015",
        "rgba(31, 224, 143,": "rgba(217, 180, 90,", "rgba(31,224,143,": "rgba(217,180,90,",
        "%231fe08f": "%23d9b45a",
}
GREEN_UP = {"--up: #d9b45a;": "--up: #1fe08f;"}

# Phones: card sections become a tight 2-per-row grid (title + icon, whole card taps through)
COMPACT_CSS = """
/* Compact card grids on phones */
@media (max-width: 639px) {
  .grid:has(> .card--link) { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
  .grid:has(> .card--link) > .card--link:last-child:nth-child(odd) { grid-column: 1 / -1; }
  .card--link { padding: 16px; min-height: 0; }
  .card--link p, .card--link .market__tag { display: none; }
  .card--link .icon { width: 36px; height: 36px; margin-bottom: 12px; }
  .card--link .icon svg { width: 18px; height: 18px; }
  .card--link h3, .grid--4 .card--link h3 { font-size: 1.05rem; line-height: 1.2; margin-bottom: 10px; }
  .card--link .market__top { margin-bottom: 0; }
  .card--link .market__spark { height: 44px; margin: auto -16px 10px; }
  .card--link .card__more { margin-top: auto; font-size: .82rem; }
  .sub-head { margin-top: 36px; }
}
"""

# Website Design Field Guide pass (G-numbers refer to the guide's entries), on top of gold-green-compact
FIELD_POST = {
    # G143: drop small labels that only restate the heading under them
    '<p class="eyebrow">Markets</p>\n': "", '<p class="eyebrow">How it works</p>\n': "",
    '<p class="eyebrow">Global presence</p>\n': "", '<p class="eyebrow">Clients</p>\n': "",
    '<p class="eyebrow">Our values</p>\n': "", '<p class="eyebrow">Open roles</p>\n': "",
    '<p class="eyebrow">How we work</p>\n': "",
    # G156: "real" as filler -> specifics
    "Real addresses, real people. Visit us": "Visit us",
    "a broker with real expertise, real service and real offices,": "a broker with market expertise, personal service and offices you can walk into,",
    "Work that matters to real clients": "Work our clients feel directly",
    "Because we have real offices, you can sit down with us face to face.": "With offices in London, Beirut and Baalbek, you can sit down with us face to face.",
    "real people, real follow-up and offices you can visit.": "people who follow up, and offices you can visit.",
    "live markets and real client questions": "live markets and client questions",
    "Real responsibility": "Responsibility from the start",
    # G142: a list of cities reads as a list, not dot-separated tokens
    "London · Beirut · Baalbek": "London, Beirut and Baalbek",
    # G047: no fake 1.15s progress bar for an instant action; confirm straight away
    'btn.classList.add("is-busy");\n      setTimeout(function () { btn.classList.remove("is-busy"); btn.classList.add("is-done"); finish(); }, 1150);':
        'btn.classList.add("is-done"); finish();',
    # G036-038: inline errors linked to their fields instead of browser bubbles
    "form.reportValidity();": "if (window.wfxInlineErrors) window.wfxInlineErrors(form); else form.reportValidity();",
    # G116: scroll-velocity tilt only for a fine pointer, skipped on touch
    "if (tiltGrids.length && !RM) {": 'if (tiltGrids.length && !RM && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {',
}
FIELD_CSS = COMPACT_CSS + """
/* ===== Field guide pass ===== */
/* G026: balanced headings, no orphans in body copy */
h1, h2, h3 { text-wrap: balance; }
p, li { text-wrap: pretty; }
/* G151: no generic blurry glow behind the hero copy */
.hero__glow { display: none; }
/* G150: no simulated "live" pulses; pins are static */
.map__pin circle.ring { animation: none; opacity: .35; transform: scale(1.5); }
.pill .dot { animation: none; }
/* G159 + G100: reading content is there immediately; only card grids get a short, capped stagger */
.js .reveal { opacity: 1; transform: none; transition: none; }
.js .card.reveal:not(.is-in) { opacity: 0; transform: translateY(12px); }
.js .card.reveal { transition: opacity .45s var(--ease), transform .45s var(--ease), border-color .3s, box-shadow .35s; transition-delay: calc(min(var(--i, 0), 4) * 50ms); }
@media (prefers-reduced-motion: reduce) { .js .card.reveal:not(.is-in) { opacity: 1; transform: none; } }
/* G021: tactile press, independent of the magnetic transform */
.btn, .card--link { transition-property: transform, scale, background, border-color, box-shadow, color; }
.btn:active, .card--link:active { scale: .96; transition-duration: .08s; }
.btn[disabled], .btn[aria-disabled="true"] { opacity: .5; cursor: not-allowed; scale: 1; }
/* G020: layered shadows instead of one flat blur */
.btn--primary { box-shadow: inset 0 1px 0 rgba(255, 255, 255, .28), 0 1px 2px rgba(0, 0, 0, .45), 0 8px 20px -8px rgba(217, 180, 90, .55); }
.card { box-shadow: inset 0 1px 0 rgba(255, 255, 255, .04), 0 1px 2px rgba(0, 0, 0, .35), 0 12px 32px -20px rgba(0, 0, 0, .8); }
/* G051: header condenses on the way down, restores near the top (fixed, so no layout shift) */
.nav { transition: background .3s, border-color .3s, backdrop-filter .3s, height .3s var(--ease); }
.brand__logo { transition: height .3s var(--ease); }
.nav.is-condensed { height: 56px; }
.nav.is-condensed .brand__logo { height: 36px; }
/* G083 + G050: sticky bar steps aside while typing; final content is never trapped under it */
body.is-typing .sticky-cta { transform: translateY(140%); }
.footer { padding-bottom: calc(96px + env(safe-area-inset-bottom)); }
/* G093: checkmark draws in when the message is ready */
.btn--progress.is-done .btn__done svg path { stroke-dasharray: 24; stroke-dashoffset: 24; animation: wfxCheck .4s var(--ease) .1s forwards; }
@keyframes wfxCheck { to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .btn--progress.is-done .btn__done svg path { animation: none; stroke-dashoffset: 0; } .sk { animation: none; } }
/* G036-038: inline field errors */
.form .field__err, .field .field__err { font-size: .82rem; color: #ff8a8f; margin: 0; display: flex; gap: 6px; align-items: center; }
.field [aria-invalid="true"] { border-color: #ff5c63; }
.switch .field__err { flex-basis: 100%; }
"""
FIELD_JS = r"""
/* ===== Field guide pass ===== */
(function () {
  /* G051: condense the header after 80px down, restore above 40px (hysteresis stops flicker) */
  var nav = document.querySelector(".nav"), cond = false;
  function onY() {
    var y = window.scrollY;
    if (!cond && y > 80) { cond = true; nav.classList.add("is-condensed"); }
    else if (cond && y < 40) { cond = false; nav.classList.remove("is-condensed"); }
  }
  if (nav) { window.addEventListener("scroll", onY, { passive: true }); onY(); }

  /* G083: hide the sticky bar while a field has focus (phone keyboard open) */
  document.addEventListener("focusin", function (e) {
    if (e.target.matches("input, textarea, select")) document.body.classList.add("is-typing");
  });
  document.addEventListener("focusout", function () { document.body.classList.remove("is-typing"); });

  /* G036-038: inline errors, linked with aria-describedby, focus the first problem */
  function msg(el) {
    if (el.validity.valueMissing) return el.type === "checkbox" ? "Please tick this box to continue." : "Please fill in this field.";
    if (el.validity.typeMismatch && el.type === "email") return "Enter an email address like name@example.com.";
    return el.validationMessage;
  }
  function setErr(el) {
    var id = el.id + "-err", box = document.getElementById(id);
    if (el.checkValidity()) {
      el.removeAttribute("aria-invalid");
      if (box) box.remove();
      var d = (el.getAttribute("aria-describedby") || "").replace(id, "").trim();
      if (d) el.setAttribute("aria-describedby", d); else el.removeAttribute("aria-describedby");
      return true;
    }
    if (!box) {
      box = document.createElement("p"); box.className = "field__err"; box.id = id;
      (el.closest(".field, .switch") || el.parentNode).appendChild(box);
      var ds = el.getAttribute("aria-describedby");
      el.setAttribute("aria-describedby", ds ? ds + " " + id : id);
    }
    box.textContent = msg(el);
    el.setAttribute("aria-invalid", "true");
    return false;
  }
  window.wfxInlineErrors = function (form) {
    var first = null;
    form.querySelectorAll("input, select, textarea").forEach(function (el) {
      if (!el.willValidate) return;
      if (!setErr(el) && !first) first = el;
      if (!el.dataset.wfxWatch) {
        el.dataset.wfxWatch = "1";
        el.addEventListener(el.type === "checkbox" ? "change" : "input", function () { if (el.hasAttribute("aria-invalid")) setErr(el); });
        el.addEventListener("blur", function () { if (el.hasAttribute("aria-invalid")) setErr(el); });
      }
    });
    if (first) first.focus();
  };
})();
"""
ARROW = ICONS["arrow"]


def strip_button_arrows(html):
    # G141: arrows stay on links that move you forward ("Learn more"), not on action buttons
    return re.sub(r'(<(a|button) class="btn[^"]*"[^>]*>(?:(?!</a>|</button>).)*?)\s*' + re.escape(ARROW), r"\1", html)


VARIANTS = {
    # name: (colour swaps, replacements applied after the swaps, extra CSS[, extra JS, html hook])
    "gold": (GOLD, {}, ""),
    "gold-green": (GOLD, GREEN_UP, ""),  # gold brand, green bullish candles
    "gold-green-compact": (GOLD, GREEN_UP, COMPACT_CSS),  # + 2-per-row card grids on phones
    "field-guide": (GOLD, {**GREEN_UP, **FIELD_POST}, FIELD_CSS, FIELD_JS, strip_button_arrows),
}


def build_variant(name, spec):
    colors, post, extra_css = spec[:3]
    extra_js = spec[3] if len(spec) > 3 else ""
    html_hook = spec[4] if len(spec) > 4 else (lambda h: h)
    import shutil
    out = ROOT / name
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(ROOT / "assets", out / "assets")

    def recolor(text):
        for a, b in colors.items():
            text = text.replace(a, b).replace(a.upper(), b)
        for a, b in post.items():
            text = text.replace(a, b)
        return text

    for f in ["assets/css/style.css", "assets/js/main.js"]:
        (out / f).write_text(recolor((ROOT / f).read_text()) + (extra_css if f.endswith(".css") else extra_js))
    for f in ROOT.glob("*.html"):
        html = html_hook(recolor(f.read_text()))
        html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
        html = html.replace(f'href="{SITE_URL}', f'href="{SITE_URL}{name}/').replace(f'content="{SITE_URL}', f'content="{SITE_URL}{name}/')
        (out / f.name).write_text(html)
    print("wrote variant", name)


if __name__ == "__main__":
    main()
    for _name, _spec in VARIANTS.items():
        build_variant(_name, _spec)
