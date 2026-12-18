# WallsFX website

Static HTML/CSS/JS site. No build step is needed to host it: the `.html` files in the repo root, plus `assets/`, are the whole site.

## Pages
Home (`index.html`), About, Careers, Blog (+ one article), Contact, Privacy Policy, Terms & Conditions, Risk Disclosure, 404.

## Before launch: fill in the placeholders
Search the repo for `[PLACEHOLDER` — each one is shown on the page in a yellow dashed box so it can't be missed. They cover things we must not invent:
- legal entity name, registration number, regulator and licence number
- restricted jurisdictions, client-money arrangements, complaints procedure
- trading platform name, payment methods, tradable instrument count, support hours
- testimonials (real, consented reviews only), job openings, blog articles
- legal pages are drafts and must be reviewed by a lawyer/compliance

## Editing
Page content lives in `_src/pages/*.html`; the shared header, footer, risk warning and `<head>` live in `_src/build.py`. After editing, run:

```
python3 _src/build.py
```

Settings at the top of `_src/build.py`:
- `SITE_URL` – change to `https://wallsfx.com/` when the domain points here (used for canonical and Open Graph tags).
- `OPEN_ACCOUNT_URL` / `LOGIN_URL` – currently go to the contact form; swap for the client-portal links when available.

## Prices
The ticker, market sparklines and dashboard mockup use **simulated** prices generated in the browser and are labelled "Illustrative · not live". To show real data, replace `tick()` in `assets/js/main.js` with a feed from a licensed price provider and remove the labels.

## Contact form
There is no server, so the form opens the visitor's email app addressed to customerservice@wallsfx.com. To receive submissions directly, point the form at a form service (e.g. Formspree) or your CRM.

## Hosting
Deployed with GitHub Pages from the `main` branch. To use the wallsfx.com domain: add a `CNAME` file containing `wallsfx.com`, set the domain in the repo's Settings → Pages, and point DNS to GitHub Pages.
