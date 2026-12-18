"""Content for the detail pages that the clickable grid cards open.

Each entry becomes _src/pages/<out>.html when build.py runs. Keep facts to what WallsFX
has confirmed; anything else goes in a [PLACEHOLDER: ...] so it is visible on the page.
"""

PH = lambda t: f'<span class="ph">[PLACEHOLDER: {t}]</span>'

OPEN = ("Open Account", "{{OPEN_ACCOUNT_URL}}")
LOGIN = ("Log in", "{{LOGIN_URL}}")
TALK = ("Talk to our team", "contact.html?topic=markets#form")
CV = ("Send your CV", "mailto:customerservice@wallsfx.com?subject=Job%20application")

GROUPS = {
    "markets": ("Markets", "index.html#markets"),
    "why": ("Why WallsFX", "index.html#why"),
    "values": ("Our values", "about.html#values"),
    "careers": ("Careers", "careers.html"),
}

DETAILS = [
    # ---------------- Markets ----------------
    dict(out="market-forex.html", group="markets", icon="globe", tag="FX",
         title="Forex trading", h1="Trade the world's most liquid market",
         desc="Trade major, minor and cross currency pairs with WallsFX. See how forex trading works, what moves currencies and how we support you.",
         lead="Currencies move on interest rates, inflation, growth and politics. WallsFX lets you trade those moves in both directions, from one account, with a team you can call.",
         overview=["Forex is the exchange of one currency for another. Prices are quoted in pairs such as EUR/USD: when you buy the pair, you profit if the euro strengthens against the dollar; when you sell, you profit if it weakens.",
                   "Because currencies are traded around the world, the market is open around the clock during the working week, so you can react to news from London, New York or Asia as it breaks."],
         offer=[("Majors, minors and crosses", "Trade the pairs that matter to you, from EUR/USD and GBP/USD to less common crosses."),
                ("Go long or short", "Take a view in either direction. A falling currency is an opportunity too."),
                ("Risk tools on every order", "Set stop-loss and take-profit levels before you trade, and adjust them as the market moves."),
                ("People who explain the moves", "Ask our team what a central-bank decision or data release could mean for your positions.")],
         facts=[("Available pairs", PH("number of FX pairs")), ("Trading hours", PH("e.g. Monday 00:00 to Friday 23:59 server time")),
                ("Typical spreads", PH("e.g. from X pips on EUR/USD")), ("Maximum leverage", PH("by client type and regulator"))],
         cta=("Start trading forex", "Open an account in minutes, or speak to our team first.", [OPEN, TALK])),
    dict(out="market-stocks.html", group="markets", icon="chart", tag="Equities",
         title="Stock trading", h1="Act on earnings, not just headlines",
         desc="Trade price moves in leading global companies with WallsFX, going long or short from the same account as your forex.",
         lead="Company results, product launches and guidance can move a share price in minutes. With WallsFX you can take a position on leading global companies, up or down.",
         overview=["Stock trading with WallsFX lets you speculate on the price of shares in listed companies. You can buy if you expect a company's share price to rise, or sell if you expect it to fall.",
                   f"Product type: {PH('e.g. share CFDs or direct shares')}. Check the product details before you trade, as costs, dividends and voting rights differ by product."],
         offer=[("Leading global companies", "Follow the names you know and trade the moves around their results and news."),
                ("Long or short", "Express a view in either direction, including hedging an existing portfolio."),
                ("One account for every market", "Trade shares next to your currencies, commodities and indices without moving money between brokers."),
                ("Earnings-season support", "Our team can walk you through how results days, gaps and volatility affect risk.")],
         facts=[("Available stocks", PH("number and exchanges")), ("Trading hours", PH("follows each exchange's hours")),
                ("Commission", PH("per-trade commission, if any")), ("Maximum leverage", PH("by client type and regulator"))],
         cta=("Start trading stocks", "Open an account and trade shares alongside every other market.", [OPEN, TALK])),
    dict(out="market-commodities.html", group="markets", icon="spark", tag="Raw materials",
         title="Commodity trading", h1="Gold for shelter, oil for momentum",
         desc="Trade gold, oil and other commodities with WallsFX. Learn what drives commodity prices and how we help you manage the risk.",
         lead="Commodities react to inflation, supply shocks, weather and geopolitics. WallsFX gives you access to the raw materials that move global markets.",
         overview=["Gold is often seen as a store of value when uncertainty rises, while oil swings with supply decisions, demand and conflict. Each commodity has its own drivers, and they can move sharply.",
                   "With WallsFX you can trade commodity prices in both directions without owning, storing or delivering the physical goods."],
         offer=[("Precious metals", "Trade gold (XAU/USD) and other metals as a hedge or a directional view."),
                ("Energy", "Take positions on oil as supply and demand headlines move the price."),
                ("Clear risk controls", "Commodities can gap on news. Set stop-loss and take-profit levels on every order."),
                ("Context from our team", "Ask us what an inventory report or a supply decision could mean for your trade.")],
         facts=[("Available commodities", PH("list, e.g. gold, silver, oil")), ("Trading hours", PH("per instrument")),
                ("Typical spreads", PH("e.g. from X on XAU/USD")), ("Maximum leverage", PH("by client type and regulator"))],
         cta=("Start trading commodities", "Open an account to trade gold, oil and more.", [OPEN, TALK])),
    dict(out="market-indices.html", group="markets", icon="target", tag="Benchmarks",
         title="Index trading", h1="A whole economy in a single position",
         desc="Trade major stock indices such as the US30 and NAS100 with WallsFX, and take a view on an entire market at once.",
         lead="An index tracks a basket of leading companies. Trading it lets you act on the direction of a whole market without picking individual stocks.",
         overview=["Indices such as the US30 and NAS100 reflect the performance of groups of large companies. They are popular because a single position gives you broad exposure to an economy or a sector.",
                   "You can buy an index if you expect the market to rise or sell if you expect it to fall, and use it to hedge a portfolio of shares."],
         offer=[("Major global benchmarks", "Trade the indices that lead market headlines, including the US30 and NAS100."),
                ("Diversified exposure", "One position spreads your view across many companies instead of one."),
                ("Hedge your portfolio", "Offset the risk of a share portfolio by taking an opposite index position."),
                ("Guidance on volatility", "Our team can explain how data releases and the market open affect index prices.")],
         facts=[("Available indices", PH("list of indices")), ("Trading hours", PH("per index")),
                ("Typical spreads", PH("e.g. from X points on US30")), ("Maximum leverage", PH("by client type and regulator"))],
         cta=("Start trading indices", "Open an account and trade the world's benchmarks.", [OPEN, TALK])),

    # ---------------- Why WallsFX pillars ----------------
    dict(out="why-expertise.html", blurb="Our team works the markets every day. Ask about margin, spreads or a sudden move and get a straight answer.", group="why", icon="book", tag="Pillar",
         title="Our expertise", h1="Answers from people who know the markets",
         desc="WallsFX clients get straight answers on margin, spreads and market moves from a team that works the markets every day.",
         lead="Trading platforms are easy to find. Knowledgeable people who explain what is happening, and what it means for your account, are not.",
         overview=["Our team follows forex, stocks, commodities and indices every day. When a market moves sharply, when you're unsure about margin, or when a cost on your statement needs explaining, you get a clear answer.",
                   "We explain risk honestly. If a trade carries more risk than it looks, we'll say so."],
         offer=[("Onboarding walkthrough", "We help you understand leverage, margin, spreads and swaps before your first trade."),
                ("Market context", "Ask what a central-bank decision, data release or company result could mean for your positions."),
                ("Platform guidance", "Learn to place orders, set stop-losses and read your account balance correctly."),
                ("Education", "Plain-language guides on our blog, starting with how leverage really works.")],
         facts=None,
         cta=("Trade with experts behind you", "Open an account, or ask our team a question first.", [OPEN, TALK])),
    dict(out="why-service.html", blurb="You are a client, not a ticket number. Reach us by phone, email or in person in London, Beirut and Baalbek.", group="why", icon="user", tag="Pillar",
         title="Personalized service", h1="You're a client, not a ticket number",
         desc="WallsFX offers personal service by phone, email and in person at our offices in London, Beirut and Baalbek.",
         lead="Every client deals with a team that knows their account and goals. Reach us the way that suits you: phone, email or in person.",
         overview=["Many online brokers hide behind chatbots and ticket queues. We do the opposite. Our teams in London, Beirut and Baalbek are there to help you open your account, fund it and trade with confidence.",
                   "Because we have real offices, you can sit down with us face to face."],
         offer=[("Direct contact", "Call +961 78 878 232 or email customerservice@wallsfx.com and speak to a person."),
                ("Three offices", "Visit us in London, Beirut or Baalbek for help in person."),
                ("Help with your account", "From identity checks to deposits and withdrawals, we guide you through each step."),
                ("Support that follows up", "We stay with an issue until it is resolved, and tell you what we did.")],
         facts=[("Support hours", PH("support hours and time zone")), ("Languages", PH("supported languages"))],
         cta=("Get service that answers", "Open an account, or contact our team today.", [OPEN, ("Contact us", "contact.html")])),
    dict(out="why-technology.html", blurb="Fast order execution, clear charts and risk tools that work as well on your phone as on your desk.", group="why", icon="chip", tag="Pillar",
         title="Cutting-edge technology", h1="Tools that get out of your way",
         desc="Fast execution, clear charts and built-in risk controls that work on desktop and mobile. See the technology behind WallsFX.",
         lead="Good technology should make trading clearer and faster, not more complicated. We give you the tools to read the market and act on it from any device.",
         overview=[f"Our trading platform, {PH('platform name, e.g. MetaTrader 5')}, gives you live charts, watchlists and order tickets in one place, on desktop, web and mobile.",
                   "Risk controls are built into every order, so you can set your exit before you enter."],
         offer=[("Live charts and watchlists", "Candlesticks, timeframes and indicators, alongside the markets you follow."),
                ("Fast order execution", f"Execution model: {PH('e.g. market execution, average speed if verified')}."),
                ("Risk controls", "Stop-loss and take-profit on every order, plus clear margin and equity figures."),
                ("Every device", "Trade from your desk or your phone, with the same account and positions.")],
         facts=[("Platform", PH("platform name")), ("Devices", PH("e.g. Windows, macOS, web, iOS, Android"))],
         cta=("See the platform for yourself", "Open an account and get access on every device.", [OPEN, LOGIN])),

    # ---------------- Values ----------------
    dict(out="value-integrity.html", blurb="Clear pricing, honest risk warnings and no pressure to trade. If a product isn't right for you, we'll tell you.", group="values", icon="scale", tag="Value",
         title="Integrity & Ethics", h1="Trade with Honesty: open about costs and risk",
         desc="How integrity and ethics shape the way WallsFX prices, explains and supports trading for its clients.",
         lead="Trust is the most valuable thing a broker has. We protect it by being open about how trading works, what it costs and what can go wrong.",
         overview=["We never pressure anyone to trade, and we keep client interests ahead of short-term revenue. If a product isn't suitable for you, we'll tell you.",
                   "Our risk warnings are written in plain language, and our legal documents are easy to find."],
         offer=[("Clear pricing", "Know what you pay before you trade: spreads, commissions and overnight charges."),
                ("Plain risk warnings", "Leveraged products can lose more than you deposit. We say so clearly."),
                ("No pressure", "We help you decide. We don't push you to trade more."),
                ("Published policies", "Read our Privacy Policy, Terms and Risk Disclosure any time.")],
         facts=[("Regulator", PH("regulator and licence number")), ("Client funds", PH("how client money is held"))],
         cta=("Trade with a broker you can trust", "Open an account, or read our Risk Disclosure first.", [OPEN, ("Risk Disclosure", "risk-disclosure.html")])),
    dict(out="value-service.html", blurb="Questions get answered by people who can fix them, and we follow up until they're resolved.", group="values", icon="heart", tag="Value",
         title="Excellence in Client Service", h1="Questions answered by people who can fix them",
         desc="Excellence in client service at WallsFX: real people, real follow-up and offices you can visit.",
         lead="Service is not a department at WallsFX. It is how everyone here works.",
         overview=["When you contact us, you reach someone who can solve your problem or who will take it to the person who can. We follow up until it is resolved.",
                   "We treat every client the way we'd want to be treated, whatever the size of their account."],
         offer=[("Reachable people", "Phone, email or in person, without endless menus."),
                ("Ownership", "One person takes responsibility for your request from start to finish."),
                ("Follow-up", "We confirm what we did and check the issue is closed."),
                ("Feedback that counts", "Tell us what to improve. We listen and act on it.")],
         facts=None,
         cta=("Experience the difference", "Open an account, or talk to us first.", [OPEN, ("Contact us", "contact.html")])),
    dict(out="value-innovation.html", blurb="We keep improving our tools so placing, managing and reviewing a trade takes fewer taps and less guesswork.", group="values", icon="spark", tag="Value",
         title="Innovation & Tech", h1="Fewer taps, less guesswork",
         desc="How WallsFX uses technology to make placing, managing and reviewing trades clearer, faster and safer.",
         lead="We keep improving our tools so trading takes less effort and leaves less room for mistakes.",
         overview=["We look for better ways to place, manage and review trades, and adopt technology that makes trading clearer, faster and safer for our clients.",
                   "From charting to risk controls, every improvement starts with the same question: does this help the client make a better decision?"],
         offer=[("Modern platform", "Charts, watchlists and orders on one screen."),
                ("Mobile first", "Everything you need works on your phone."),
                ("Built-in safeguards", "Stop-loss and take-profit on every order."),
                ("Continuous improvement", "We review client feedback and keep refining the experience.")],
         facts=None,
         cta=("Trade with better tools", "Open an account and try the platform.", [OPEN, LOGIN])),
    dict(out="value-client.html", blurb="Your goals and experience shape the account, the support and the education we offer you.", group="values", icon="target", tag="Value",
         title="Client-Centric Solutions", h1="Your goals shape your account",
         desc="Client-centric solutions at WallsFX: support, education and accounts shaped by your experience and goals.",
         lead="One size does not fit every trader. Your experience, goals and appetite for risk shape the support and education we offer you.",
         overview=["A first-time trader needs different help from someone who has traded for years. We take time to understand where you are and what you want to achieve.",
                   "Then we tailor the guidance, education and support you receive."],
         offer=[("Tailored onboarding", "Guidance that matches your experience level."),
                ("Account options", f"Account types: {PH('account types, if more than one')}."),
                ("Education", "Guides and explanations for the markets you trade."),
                ("Ongoing check-ins", "Support that adapts as your trading develops.")],
         facts=None,
         cta=("Build an account around you", "Tell us your goals and we'll take it from there.", [OPEN, ("Contact us", "contact.html")])),

    # ---------------- Careers: why join us ----------------
    dict(out="careers-learn.html", blurb="Work beside people who trade and explain forex, stocks, commodities and indices every day.", group="careers", icon="chart", tag="Why join us",
         title="Learn the markets up close", h1="Learn faster than any course can teach you",
         desc="At WallsFX you work beside people who trade and explain forex, stocks, commodities and indices every day.",
         lead="Whether you join in client service, operations or technology, you'll understand how markets work from the people who explain them to clients daily.",
         overview=["Markets don't stand still, and neither will you. You'll see how news moves prices, how risk is managed and how clients make decisions.",
                   "We share knowledge openly across teams, so questions are welcome."],
         offer=[("Hands-on exposure", "Work with live markets and real client questions from day one."),
                ("Mentoring", "Learn from colleagues with market experience."),
                ("Cross-team learning", "See how service, operations and technology fit together."),
                ("Development", PH("training budget or certifications, if offered"))],
         facts=None,
         cta=("Start your career in markets", "Send us your CV and tell us what you'd bring.", [CV, ("See open roles", "careers.html#roles")])),
    dict(out="careers-ownership.html", blurb="We're a focused team, so your ideas reach the people who decide and your work shows quickly.", group="careers", icon="user", tag="Why join us",
         title="Own your work", h1="Your ideas reach the people who decide",
         desc="WallsFX is a focused team where your work has a visible effect on clients and the business.",
         lead="In a focused team, there is no hiding and no waiting in line. Good ideas get heard and put to work quickly.",
         overview=["You'll take responsibility for meaningful work early, see its impact on clients quickly and get direct feedback.",
                   "We value people who notice what could be better and do something about it."],
         offer=[("Real responsibility", "Own projects and outcomes, not just tasks."),
                ("Short decision paths", "Talk directly to the people who make decisions."),
                ("Visible impact", "See how your work improves the client experience."),
                ("Recognition", PH("benefits or recognition programme, if any"))],
         facts=None,
         cta=("Bring your ideas", "Send your CV and a note on what you'd improve first.", [CV, ("See open roles", "careers.html#roles")])),
    dict(out="careers-offices.html", blurb="Collaborate across London, Beirut and Baalbek, with colleagues who bring different perspectives.", group="careers", icon="globe", tag="Why join us",
         title="Three offices, one team", h1="Work across London, Beirut and Baalbek",
         desc="Join a WallsFX team that collaborates across offices in London, Beirut and Baalbek.",
         lead="Our offices bring together different markets and perspectives. You'll work with colleagues across all three.",
         overview=["London connects us to one of the world's largest financial centres. Beirut and Baalbek keep us close to our clients in Lebanon.",
                   "Working across offices means more perspectives on every problem."],
         offer=[("London", "741 High Road, London N12 0BP."),
                ("Beirut", "Zalka Highway, City Moussa Center, Block C, 10th Floor."),
                ("Baalbek", "Ras el Ein Street, Diab Building, 1st Floor."),
                ("Working pattern", PH("e.g. office-based, hybrid"))],
         facts=None,
         cta=("Find your place on the team", "Send your CV and tell us which office suits you.", [CV, ("See open roles", "careers.html#roles")])),
]


def card(d, extra_class=""):
    """Grid card markup that links to a detail page."""
    return (f'<a class="card card--glow card--link reveal{extra_class}" href="{d["out"]}">'
            f'<div class="icon">{{{{icon:{d["icon"]}}}}}</div><h3>{d["title"]}</h3><p>{d.get("blurb", d["desc"])}</p>'
            f'<span class="card__more">Learn more {{{{icon:arrow}}}}</span></a>')


def render(d):
    import json
    meta = {"title": f'{d["title"]} | WallsFX', "description": d["desc"], "nav": "", "out": d["out"]}
    gname, ghref = GROUPS[d["group"]]
    overview = "".join(f"<p>{p}</p>" for p in d["overview"])
    offer = "".join(f'<article class="card reveal"><div class="icon">{{{{icon:check}}}}</div><h3>{t}</h3><p>{x}</p></article>' for t, x in d["offer"])
    facts = ""
    if d.get("facts"):
        rows = "".join(f'<div class="fact"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in d["facts"])
        facts = f'<div class="reveal"><h2 class="h-sm">Key details</h2><dl class="facts">{rows}</dl></div>'
    related = [x for x in DETAILS if x["group"] == d["group"] and x["out"] != d["out"]]
    rel = "".join(f'<a class="related__item" href="{x["out"]}"><span>{x["title"]}</span>{{{{icon:arrow}}}}</a>' for x in related)
    t, sub, buttons = d["cta"]
    btns = "".join(
        f'<a class="btn {"btn--primary" if i == 0 else "btn--ghost"}" href="{h}"{" data-magnetic" if i == 0 else ""}>{l}{" {{icon:arrow}}" if i == 0 else ""}</a>'
        for i, (l, h) in enumerate(buttons))
    risk = '<small>Trading leveraged products carries a high risk of loss. Losses can exceed deposits.</small>' if d["group"] != "careers" else ""
    return f'''<!--{json.dumps(meta)}-->
<section class="page-hero">
  <div class="container">
    <p class="breadcrumb"><a href="index.html">Home</a> / <a href="{ghref}">{gname}</a> / {d["title"]}</p>
    <p class="eyebrow reveal">{d["title"]}</p>
    <h1 class="reveal" style="--i:1">{d["h1"]}</h1>
    <p class="lead reveal" style="--i:2">{d["lead"]}</p>
    <div class="btn-row reveal" style="--i:3;margin-top:28px">{btns}</div>
  </div>
</section>

<section class="section">
  <div class="container split split--top">
    <div class="reveal"><h2 class="h-sm">Overview</h2><div class="prose">{overview}</div></div>
    {facts}
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="section-head reveal"><p class="eyebrow">What WallsFX offers</p><h2>How we can help</h2></div>
    <div class="grid grid--2 tilt-grid" data-stagger>{offer}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="related reveal"><h2 class="h-sm">Explore more in {gname}</h2><div class="related__list">{rel}</div></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="cta reveal">
      <h2>{t}</h2>
      <p class="lead">{sub}</p>
      <div class="btn-row">{btns}</div>
      {risk}
    </div>
  </div>
</section>
'''


def by_group(g):
    return [d for d in DETAILS if d["group"] == g]
