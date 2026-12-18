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
    mlinks = "\n".join(
        f'    <a class="mm-link" href="{href}"{CUR if key == active else ""}>{label} {ICONS["arrow"]}</a>'
        for key, href, label in NAV
    )
    return f"""<a class="skip-link" href="#main">Skip to content</a>

<div class="ticker" role="region" aria-label="Illustrative market prices">
  <div class="ticker__label"><b>Illustrative</b> · not live</div>
  <div class="ticker__viewport"><div class="ticker__track" aria-live="off"></div></div>
</div>

<header class="nav">
  <div class="container nav__inner">
    <a class="brand" href="index.html" aria-label="WallsFX home">
      <img src="assets/img/logo-mark.svg" alt="" width="30" height="30">
      <span>Walls<b>FX</b></span>
    </a>
    <nav aria-label="Main">
      <ul class="nav__links">
{links}
      </ul>
    </nav>
    <div class="nav__actions">
      <a class="nav__login" href="{LOGIN_URL}">Log in</a>
      <a class="btn btn--primary btn--sm" href="{OPEN_ACCOUNT_URL}">Open Account</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span></button>
  </div>
</header>

<div class="mobile-menu" id="mobile-menu">
  <nav aria-label="Mobile">
{mlinks}
  </nav>
  <div class="btn-row">
    <a class="btn btn--ghost" href="{LOGIN_URL}">Log in</a>
    <a class="btn btn--primary" href="{OPEN_ACCOUNT_URL}">Open Account</a>
  </div>
</div>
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
        <a class="brand" href="index.html" aria-label="WallsFX home"><img src="assets/img/logo-mark.svg" alt="" width="30" height="30"><span>Walls<b>FX</b></span></a>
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


def page(meta, body):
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
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Inter+Tight:wght@500;600;700&amp;display=swap">
<link rel="stylesheet" href="assets/css/style.css">
<script>document.documentElement.classList.add("js")</script>
{meta.get("head", "")}</head>
<body class="{body_class}">
{header(meta.get("nav"))}
<main id="main">
{body}
</main>

{footer()}
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


def main():
    for f in sorted(SRC.glob("*.html")):
        text = f.read_text()
        m = re.match(r"<!--(\{.*?\})-->\n", text, re.S)
        meta = json.loads(m.group(1))
        body = text[m.end():]
        body = body.replace("{{OPEN_ACCOUNT_URL}}", OPEN_ACCOUNT_URL).replace("{{LOGIN_URL}}", LOGIN_URL)
        body = body.replace("{{RISK_WARNING}}", RISK_WARNING)
        body = re.sub(r"\{\{icon:(\w+)\}\}", icon, body)
        (ROOT / meta["out"]).write_text(page(meta, body))
        print("wrote", meta["out"])


if __name__ == "__main__":
    main()
