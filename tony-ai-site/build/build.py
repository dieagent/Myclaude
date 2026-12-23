"""Builds every page of the Ton'y Ai website. Run: python3 build/build.py"""
import re
import content
from lib import *
import lib

S, F, G = lib.SOLUTIONS, lib.FEATURES, lib.GUIDES
by = lambda items, slug: next(x for x in items if x["slug"] == slug)
Q = content

# ---------- home ----------
home = open(HERE + "/home.html").read()
lib.page_faq.extend(re.findall(r'<button aria-expanded="false" aria-controls="a\d+">(.*?)<svg.*?<p>(.*?)</p>', home, re.S))
home = home.replace("{{GUIDES}}", guides(["first-campaign", "targeting", "credits-and-ton"]))
page("index.html", "Ton'y Ai: the AI ads agent for Telegram",
     "Plan Telegram ad campaigns by chatting. Ton'y suggests targeting, writes ad copy, makes ad images and waits for your approval. Made by Teles Ads.", home)


# ---------- shared bits ----------
def hero(title, text, buttons, crumb, extra="", cls=""):
    return f'<section class="hero2 {cls}"><div class="container">{crumb}<div class="hero2__in"><h1>{title}</h1><p>{t(text)}</p><div class="btns">{buttons}</div></div>{extra}</div></section>'


def light_hero(title, text, crumb, top="", button=None, note=""):
    return (f'<section class="hero3"><div class="container">{crumb}<div class="hero3__in">{top}<h1>{title}</h1><p>{t(text)}</p>{button if button is not None else btn()}'
            + (f'<small>{note}</small>' if note else "") + '</div></div></section>')


def story(eye, title, text, bullets, slides, flip=False, more=""):
    n = len(slides)
    return (f'<article class="work{" work_flip" if flip else ""}"><div class="work__text"><p class="eyebrow left">{eye}</p><h3 class="big3">{title}</h3><p class="lead">{t(text)}</p><ul>' + "".join(f"<li>{I('spark')}{b}</li>" for b in bullets)
            + f'</ul>{more}</div><div class="story" role="group" aria-label="{eye}: examples">' + "".join(f'<div class="story__slide"{"" if i == 0 else " hidden"}>{chat(m, "", ti)}</div>' for i, (ti, m) in enumerate(slides))
            + '<div class="story__nav"><span class="story__bars">' + "<i></i>" * n + f'</span><button aria-label="Previous example">{I("arrow")}</button><span class="story__count" aria-live="polite">1/{n}</span><button aria-label="Next example">{I("arrow")}</button></div></div></article>')


def sol_cards(cls=""):
    return f'<div class="roles {cls}">' + "".join(
        f'<article class="role" data-cat="{s["cat"]}"><span class="role__icon">{I(s["icon"])}</span><h3><a class="cover" href="@/solutions/{s["slug"]}.html">{s["name"]}</a></h3><p>{s["card"]}</p><span class="chip" aria-hidden="true">Explore</span></article>' for s in S) + "</div>"


TIMELINE = [("tg", "Open Ton'y", "Open @TonyadAi in Telegram. Nothing to install."), ("chat", "Say what you want to promote", "Tell Ton'y about your channel, product or bot."),
            ("target", "Talk it through", "Go over the audience, budget and ad together."), ("layers", "See the whole campaign", "Say you are ready, and Ton'y shows one complete campaign card."),
            ("shield", "Check, change, approve", "Change anything you like, then approve. Live launch: launching soon."), ("chart", "Follow the results", "See your campaigns in the Dashboard.")]

# ---------- product ----------
cards = [("Reads", "Learns your channel", ["me:Read my channel first", "bot:Done. Home cooking, mostly quick recipes.|I will keep the ad close to that.", "me:Exactly"]),
         ("Creates", "Writes the ad", ["me:Give me a few texts", "bot:**A.** Simple recipes for busy evenings.|**B.** Dinner ideas, one tap away.", "me:B, but warmer"]),
         ("Waits", "Asks before it starts", ["bot:Your campaign card is ready.|[pen] Ad  [target] Targeting|[gem] Budget  [calendar] Days", "me:Lower the budget", "bot:Updated. I wait for your approval."])]
main = light_hero("The agent that plans<br>your Telegram ads with you", "Ton'y learns about your channel, suggests who to target, writes the ad and prepares the campaign. Nothing launches until you approve it.",
                  crumbs(("How Ton'y works", "")), f'<span class="label">{I("rocket")}In beta. Launch planned for 25-28 December 2026</span>')
main += '<div class="container rise"><div class="agents">' + "".join(f'<div class="agent"><span class="label">{l}</span><div class="agent__card"><h2>{ti}</h2><small>Ton\'y, AI ads agent</small>{chat(m)}</div></div>' for l, ti, m in cards) + "</div></div>"
main += sec(head("What changes for you", "One conversation.<br>The whole campaign.") + gcards([
    ("chat", "Simple", "If you can send a message, you can plan a campaign."), ("bolt", "Fast", "Plan, copy and preview in one conversation."), ("shield", "In your control", "No campaign starts without your approval."),
    ("wallet", "Clear money", "Credits pay for the AI, TON pays for the ads. The two never mix."), ("hash", "Any niche", "It learns your channel first instead of using one fixed template."), ("users", "Agency behind it", "Made by Teles Ads, with human support on Telegram.")]))
main += steps("How it works", "Six steps,<br>one chat", TIMELINE)
main += '\n<section class="section section_violet"><div class="container rise">' + head("Best for", "Built for every kind of promoter") + '<div class="kinds">' + "".join(
    f'<div class="kind"><h3>{I(ic)}{n}</h3>{chat(m)}<ul>' + "".join(f"<li>{I(a)}{b}</li>" for a, b in lab) + "</ul></div>" for ic, n, m, lab in [
        ("tv", "Channels", ["me:More readers for my travel channel", "bot:Then I suggest travel topics and similar channels first."], [("eye", "Channel reading"), ("target", "Targeting"), ("pen", "Ad copy")]),
        ("rocket", "Products and bots", ["me:We launch a bot next week", "bot:Tell me who should try it first. I will plan the ad around them."], [("chat", "Plan by chat"), ("layers", "Campaign preview"), ("shield", "Your approval")]),
        ("file", "Client work", ["me:I need a report for the client", "bot:Your report is ready to export."], [("file", "Reports"), ("spark", "My creatives"), ("bell", "Daily briefing")])]) + "</div></div></section>"
main += '\n<section class="section"><div class="container rise"><div class="works">' + story("Ask", "Ask what you would ask an ads person", "Ton'y explains its suggestions in plain words. Ask why, disagree, or say you do not know the term.", ["Why this audience?", "What does targeting mean?", "What would you improve?"], [
    ("In your chat with Ton'y", ["me:Why these topics?", "bot:Your posts are about quick dinners.|People who follow those topics already like that."]), ("In your chat with Ton'y", ["me:What does targeting mean?", "bot:Choosing who sees your ad."]), ("In your chat with Ton'y", ["me:What would you improve?", "bot:The text has two ideas. I would keep one."])])
main += story("Approve", "Ton'y prepares.<br>You decide", "The plan can be ready and still wait. Only the exact preview you approved can launch.", ["Every part on one card", "Change anything before you approve", "Credits and ad budget shown separately"], [
    ("Before anything starts", ["bot:Your campaign is ready to check.", "buttons:[check] Approve|Change"]), ("Before anything starts", ["me:Change the days", "bot:Updated. Please look at the new card."]), ("Before anything starts", ["me:I will decide tomorrow", "bot:Of course. Nothing starts until you approve."])], True,
              f'<a class="tools" href="@/features.html"><span aria-hidden="true">{"".join("<i>" + I(x) + "</i>" for x in ("target", "pen", "chart", "bell"))}</span><b>See all features {I("arrow")}</b></a>') + "</div></div></section>"
main += sec(head("On your own or with Ton'y", "You can do every step.<br>Or talk it through.") + '<div class="duel"><div><h3>' + f'<span class="duel__logo">{I("sliders")}</span>On your own</h3><ul><li>Choose the targeting</li><li>Write the copy</li><li>Set the budget</li><li>Read the reports</li></ul></div>'
            + f'<div class="duel__us"><h3>{APP}Ton\'y</h3><ul><li>Suggests who to target</li><li>Writes several versions</li><li>Discusses it with you</li><li>Sends a daily briefing</li></ul></div></div>')
main += faq([("What is Ton'y Ai?", "An AI ads agent that helps you plan and run Telegram ad campaigns by chatting."), Q.Q_WHO, Q.Q_INSTALL, Q.Q_SPEND, Q.Q_LIVE])
main += cta_star("Plan the ads where<br>you already talk")
page("product.html", "How Ton'y works: your AI ads agent in Telegram | Ton'y Ai", "See how Ton'y learns your channel, suggests targeting, writes the ad and waits for your approval, all in one Telegram chat.", main, light=True)

# ---------- solutions hub ----------
cats = list(dict.fromkeys(s["cat"] for s in S))
filt = lambda names, label: f'<div class="tabs__menu filter" role="group" aria-label="{label}"><button class="tab" aria-pressed="true" data-filter="">All</button>' + "".join(f'<button class="tab" aria-pressed="false" data-filter="{c}">{c}</button>' for c in names) + "</div>"
asks = [("Channel owner", "tv", "I want more subscribers", "I will read your channel first."), ("Founder", "rocket", "We launch a bot next week", "Who should try it first?"), ("Agency", "layers", "New client, new brief", "I will prepare a few texts."), ("Beginner", "book", "What is targeting?", "Choosing who sees your ad.")]
main = hero("Your AI ads agent,<br>for whatever you promote", "Ton'y is an AI ads agent for channel owners, founders, traders, agencies, community managers and beginners. It plans Telegram ads with you in one chat.",
            btn(cls="button_white") + btn("Find your role", "button_ghost", "#roles", ""), crumbs(("Solutions", "")),
            '<div class="asks">' + "".join(f'<div class="ask"><div class="ask__me"><b>{n}</b><p>{q}</p></div><span class="ask__ava">{I(ic)}</span><p class="ask__bot"><b>Ton\'y</b>{a}</p></div>' for n, ic, q, a in asks) + "</div>"
            + facts([("12", "features in one chat"), ("2", "app languages"), ("1", "approval before a launch"), ("0", "new apps to install")]), "hero2_mid")
main += '\n<section class="section section_violet" id="roles"><div class="container rise">' + head("All solutions", "Pick what fits you", "The agent stays the same. The plan changes with your goal.") + f'<div data-filterable>{filt(cats, "Goal")}{sol_cards()}</div></div></section>'
main += steps("How it works", "Any niche,<br>one chat", [("chat", "Say what you want to promote", "A channel, a product or a bot, in your own words."), ("target", "Talk it through", "Ton'y suggests the audience, writes the ad and discusses the budget."), ("shield", "Approve the card", "Check everything on one card. Nothing launches until you approve.")],
              "What you promote changes. The way you ask does not.")
main += f'''\n<section class="section section_violet"><div class="container rise"><div class="remind"><div class="remind__text"><p class="eyebrow left">Daily briefing</p><h2 class="left">Set it once.<br>Stay updated.</h2><p>Choose a time and Ton'y sends a summary of your campaigns, right inside Telegram.</p>
<ul><li><b>{I("bell")}Your time</b>Morning, lunch or late evening. You decide.</li><li><b>{I("chart")}Your campaigns</b>A summary, so you do not have to keep checking.</li><li><b>{I("chat")}Your chat</b>Ask Ton'y about anything you see.</li></ul>{btn("Set your briefing")}</div>
<div class="remind__chat"><p class="vs__head2">{APP}Ton'y</p>{chat(["me:Send me a briefing every morning at 8", "bot:Done. You will get it every day at 08:00.", "day:Tomorrow, 08:00", "bot:Good morning. Here is your summary:|[wallet] Spend  [eye] Views|[plane] Clicks  [users] Joins", "me:Thanks. Let us plan the next one"])}</div></div></div></section>'''
main += sec(head("Why Ton'y", "It fits the way<br>you already work", "It lives in your messenger, learns your topic and keeps the decision with you.") + gcards([
    ("chat", "No new app to learn", "It works inside Telegram: a chat bot plus a mini app."), ("hash", "It learns your niche", "Ton'y reads your public channel instead of using one fixed template."), ("shield", "It asks, you decide", "No campaign starts without your approval."), ("users", "People behind it", "Made by Teles Ads, with human support on Telegram.")], 2))
main += tiles() + guides(["first-campaign", "write-a-brief", "read-your-dashboard"])
main += faq([("Does Ton'y work for my niche?", "Yes. It learns your channel first instead of using one fixed template."), Q.Q_INSTALL, Q.Q_XP, Q.Q_LANG, Q.Q_SPEND]) + cta_night()
page("solutions.html", "Solutions: Telegram ads for every kind of promoter | Ton'y Ai", "Ton'y plans Telegram ads for channel owners, founders, traders, agencies, community managers and beginners. Find the page for you.", main)

# ---------- solution pages ----------
for s in S:
    main = (f'<section class="hero2 hero2_split"><div class="container">{crumbs(("Solutions", "solutions.html"), (s["name"], ""))}<div class="hero2__row"><div class="hero2__in"><h1>{s["h1"]}</h1><p>{t(s["text"])}</p><div class="btns">{btn(cls="button_white")}{btn("See how it works", "button_ghost", "#how", "")}</div></div>'
            f'<div class="glass">{chat(s["chat"])}</div></div></div></section>')
    p = s["problem"]; w = s["work"]; b = s["beyond"]
    main += sec(head("The problem", p[0], p[1]) + gcards(p[2]))
    main += sec(head("How it works", w[0]) + work(w[1]), id="how")
    main += sec(head("Good to know", b[0], b[1]) + gcards(b[2]))
    main += cta_night() + tiles("Features", "The whole campaign, feature by feature", "Every part of the plan has its own page. Tap one to see it in detail.")
    main += '<div class="gap"></div>' + cta_center("Ready to plan your campaign?") + others(s["slug"]) + guides(s["guides"]) + faq(s["faq"]) + cta_night("Tell Ton'y what you want to promote", "It plans the campaign, writes the ad and waits for your approval.")
    page(f"solutions/{s['slug']}.html", s["title"], s["desc"], main)

# ---------- features hub ----------
pos = [("channel-reading", 0, 22), ("targeting", 14.5, 0), ("ad-copy", 7, 57), ("campaign-preview", 20.5, 78), ("dashboard", 79.5, 0), ("daily-briefing", 93, 22), ("reports", 86, 57), ("wallet", 73.5, 78)]
orbit = ('<div class="orbit"><svg viewBox="0 0 1240 243" aria-hidden="true" preserveAspectRatio="none"><defs><linearGradient id="ol"><stop stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient><linearGradient id="or"><stop stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
         '<g fill="none" stroke="url(#ol)" stroke-width="4"><path d="M70 82h70c40 0 60 53 110 54h330"/><path d="M250 32h50c50 0 90 104 150 104h130.500"/><path d="M160 164h110c40 0 50-28 100-28h210.500"/><path d="M325 215h45c40 0 60-79 110-79h100.500"/></g>'
         '<g fill="none" stroke="url(#or)" stroke-width="4"><path d="M660 136h330c50-1 70-54 110-54h70"/><path d="M660 136h130c60 0 100-104 150-104h50"/><path d="M660 136h210c50 0 60 28 100 28h110"/><path d="M660 136h100c50 0 70 79 110 79h45"/></g></svg>' + APP
         + "".join(f'<a class="orbit__t" style="left:{x}%;top:{y}%" href="@/features/{sl}.html" aria-label="{by(F, sl)["name"]}">{I(by(F, sl)["icon"])}</a>' for sl, x, y in pos) + "</div>")
main = (f'<section class="hero2 hero2_mid hero2_orbit"><div class="container">{crumbs(("Features", ""))}<div class="hero2__in"><h1>One AI agent.<br>The whole campaign.</h1></div>{orbit}<div class="hero2__in"><p>Reading your channel, targeting, ad copy, preview, approval and results. Twelve features, all from one Telegram chat.</p><div class="btns">{btn(cls="button_white")}{btn("See all features", "button_ghost", "#all", "")}</div></div>'
        + facts([("12", "features"), ("3", "Teles versions to choose from"), ("1", "campaign card with everything")]) + "</div></section>")
num = lambda n: f'<span class="num">{n}</span>'
main += '\n<section class="section section_rise"><div class="container rise">' + head("How it works", "Your entire campaign,<br>run from a chat", "Describe what you need in plain language. Every step is easy to follow.") + media([
    (num(1), "Tell Ton'y what you promote", "Send your public channel or describe your product or bot. Ton'y learns the topic first.", ["[eye] Channel reading", "[chat] Plan by chat"], ["me:Here is my channel. I want more readers", "bot:Read it. Travel on a small budget.|Shall we start with the audience?"]),
    (num(2), "Shape it together", "Go through the targeting, the ad text and the budget. Ask for changes in plain words.", ["[target] Targeting", "[pen] Ad copy"], ["me:Two ad texts please, friendly", "bot:**A.** See Asia for less.|**B.** Small budget, long trips.", "me:A is great"]),
    (num(3), "Approve and follow", "Check one campaign card and approve it. Then see the results in the Dashboard.", ["[shield] You stay in control", "[chart] Dashboard"], ["bot:Your campaign is ready to check.|[gem] Budget  [calendar] Days", "buttons:[check] Approve|Change"])]) + "</div></section>"
fc = list(dict.fromkeys(f["cat"] for f in F))
main += sec(head("All features", "Everything Ton'y can do", "Search, or pick the part of the campaign you care about.") +
            f'<div class="catalog" data-filterable><div class="catalog__search"><input type="search" id="q" placeholder="Search features..." aria-label="Search features" autocomplete="off">{I("search")}</div><div class="catalog__cats filter" role="group" aria-label="Category"><b>Categories</b><button aria-pressed="true" data-filter="">All <small>{len(F)}</small></button>'
            + "".join(f'<button aria-pressed="false" data-filter="{c}">{c} <small>{sum(f["cat"] == c for f in F)}</small></button>' for c in fc)
            + '</div><div class="catalog__grid">' + "".join(f'<article class="fcard" data-cat="{f["cat"]}"><span>{I(f["icon"])}</span><h3><a class="cover" href="@/features/{f["slug"]}.html">{f["name"]}</a></h3><p>{f["card"]}</p>{"<em>Coming soon</em>" if f.get("soon") else ""}</article>' for f in F)
            + '</div><p class="catalog__none" hidden>Nothing found. Try another word, or ask Ton\'y.</p></div>', id="all")
main += cta_night("Don't see what you need?", "Ask our team. Message @Irugy or @Teiead on Telegram.", btn("Ask our team", "button_glass", "https://t.me/Irugy"))
main += '\n<section class="section section_violet"><div class="container rise">' + head("All solutions", "Find your role.<br>See what Ton'y does for it.", "Explore the features that matter for what you promote.") + sol_cards() + "</div></section>" + cta_center("Ready to plan your campaign?")
main += sec(f'<div class="split"><div class="split__text">{head("", "Two balances.<br>They never mix", "Credits pay for the AI and you buy them with Telegram Stars. TON pays for the ads. The Wallet shows both separately, so you always see where your money goes.", btn("See pricing", "button_primary", "@/pricing.html", ""), True)}</div>'
            f'<div class="balances"><div>{I("spark")}<b>Credits<small>For messages and images</small></b><em>Telegram Stars</em></div><div>{I("gem")}<b>Ad budget<small>For your ads</small></b><em>TON</em></div><div>{I("wallet")}<b>Wallet<small>Both, side by side</small></b></div></div></div>')
main += sec(head("Control", "Your channel. Your money.<br>Your decision.", "Ton'y does the preparing. The decisions stay with you.") + gcards([
    ("shield", "You approve every launch", "A campaign launches only after you approve the exact preview."), ("eye", "Nothing is hidden", "The ad, targeting, budget and days are on one card."), ("tv", "It reads public channels", "Channel reading works with public Telegram channels."), ("wallet", "Fair charging", "If Ton'y cannot answer, that message is not charged.")], 2))
main += guides(["targeting", "check-before-approve", "credits-and-ton"]) + faq([("Which features are available now?", "Ton'y is in beta. Ad images are coming soon for everyone, and live campaign launch opens when Ton'y launches."), Q.Q_IMG, Q.Q_XP, Q.Q_TON, Q.Q_SPEND, Q.Q_HELP]) + cta_night()
page("features.html", "Features: everything Ton'y can do for your Telegram ads | Ton'y Ai", "Channel reading, targeting, ad copy, campaign preview, approval, Dashboard, daily briefing and more. All 12 features of Ton'y Ai.", main)

# ---------- feature pages ----------
for f in F:
    badge = '<span class="label label_soon">Coming soon</span>' if f.get("soon") else ""
    main = (f'<section class="hero4"><img class="blur-star" src="@/assets/img/star-blur.webp" alt="" width="700" height="700"><div class="container">{crumbs(("Features", "features.html"), (f["name"], ""))}<div class="hero3__in"><div class="pair" aria-hidden="true"><span class="pair__us">{I("star")}</span><i>{I("plus")}</i><span>{I(f["icon"])}</span></div>{badge}<h1>{f["h1"]}</h1><p>{t(f["text"])}</p>{btn()}<a class="textlink" href="#uses">See examples {I("arrow")}</a></div></div></section>')
    main += ('\n<section class="section section_clip"><div class="container rise">' + head("What you can do", f["cap"][0], f["cap"][1]) + '<div class="prompts" tabindex="0" role="group" aria-label="Examples">' + "".join(
        f'<article class="prompt"><div><p>{q}</p></div><h3>{h}</h3><p>{p}</p></article>' for q, h, p in f["prompts"]) + f'</div><div class="arrows"><button aria-label="Previous">{I("arrow")}</button><button aria-label="Next">{I("arrow")}</button></div></div></section>')
    main += '\n<section class="section section_violet" id="uses"><div class="container rise">' + head("Use cases", f["benefit"] + ".", f["card"]) + media([(I(ic), h, p, [], m) for ic, h, p, m in f["uses"]]) + "</div></section>"
    main += sec(head("Good to know", "The details that matter") + gcards([("", h, p) for h, p in f["notes"]]))
    main += steps("Setup", "Start in Telegram", [("tg", "Open Ton'y", "Open @TonyadAi in Telegram. Nothing to install."), ("chat", "Say what you want to promote", "Tell Ton'y about your channel, product or bot."), (f["icon"], "Use " + (f["name"][0].lower() + f["name"][1:] if f["slug"] != "my-creatives" else "My creatives"), "Coming soon for everyone. It is in testing now." if f.get("soon") else "Ask for it in the same chat. Ton'y explains what it does.")])
    main += sec(head("Works well with", "One part of<br>the whole campaign", "Every feature lives in the same conversation.") + '<div class="related">' + "".join(
        f'<article class="fcard"><span>{I(x["icon"])}</span><h3><a class="cover" href="@/features/{x["slug"]}.html">{x["name"]}</a></h3><p>{x["benefit"]}</p></article>' for x in (by(F, r) for r in f["related"])) + "</div>")
    main += guides(f["guides"]) + faq(f["faq"]) + cta_night()
    page(f"features/{f['slug']}.html", f"{f['name']}: {f['benefit'][0].lower() + f['benefit'][1:]} | Ton'y Ai", re.sub(r"\s+", " ", f["text"]), main)

# ---------- compare ----------
own = f'<span class="app app_own" aria-hidden="true">{I("sliders")}</span>'
ok, no, part = (f'<span class="mk mk_{c}">{I(i)}<span class="sr">{w}</span></span>' for c, i, w in (("ok", "check", "Yes"), ("no", "close", "No"), ("part", "minus", "Partly")))
rows = [("Works inside a Telegram chat", "", ok, no), ("Suggests who to target", "Countries, languages, topics, channels, keywords", ok, no), ("Reads your public channel first", "To understand the topic", ok, no), ("Writes several ad texts", "Options in one conversation", ok, no),
        ("Prepares one card with the whole campaign", "Ad, targeting, budget and days", ok, no), ("You approve before a launch", "", ok, ok), ("Sends a daily briefing", "At the time you choose", ok, no), ("Makes a report for you to export", "Ready for a client or team", ok, no), ("Full manual control of every setting", "You can ask Ton'y for changes", part, ok), ("No cost for an assistant", "Ton'y uses credits", no, ok)]
main = light_hero("Ton'y vs on your own:<br>two ways to run Telegram Ads", "Running Telegram Ads yourself means choosing targeting, writing copy, setting a budget and reading reports. Ton'y brings that work into one conversation.",
                  crumbs(("Ton'y vs on your own", "")), f'<div class="versus-logos">{APP}<b>vs</b>{own}</div>', note="No new app. No ads experience needed.")
main += f'''<section class="section"><div class="container rise"><div class="vs2"><article class="vs2__us">{APP}<h2 class="sr">Ton'y</h2><p>Ton'y is an AI ads agent that works inside Telegram. You chat with it like a person. It learns about your channel, suggests who to target, writes the ad and prepares the campaign.</p><p>Everything lands on one card. Nothing launches until you approve it.</p><p><b>Choose Ton'y when you want help with the plan and the words, and one place to follow the results.</b></p><ul><li>{I("chat")}In your messenger</li><li>{I("shield")}You approve</li><li>{I("users")}Human support</li></ul></article>
<b class="vs2__vs">vs</b><article>{own}<h2 class="sr">On your own</h2><p>You plan everything by hand. You decide on the countries, topics and channels, write the ad text, prepare the image, set the budget and read the reports.</p><p>It gives you direct control over every detail. It also takes knowledge and attention, for every new campaign.</p><p><b>Choose this way when you know Telegram Ads well and enjoy doing each step yourself.</b></p><ul><li>Direct control</li><li>Your own time</li><li>Every step by hand</li></ul></article></div></div></section>'''
main += sec(head("", "Side by side", "What Ton'y does for you, and what stays with you when you work alone.") + f'<table class="cmp"><thead><tr><th scope="col">Feature</th><th scope="col">{APP}<span class="sr">Ton\'y</span></th><th scope="col">{own}<span class="sr">On your own</span></th></tr></thead><tbody>'
            + "".join(f'<tr><th scope="row">{a}{f"<small>{b}</small>" if b else ""}</th><td>{x}</td><td>{y}</td></tr>' for a, b, x, y in rows) + "</tbody></table>")
main += sec(head("", "What each way costs") + f'''<div class="snap"><div>{APP}<h3>Ton'y</h3><p class="snap__p"><span>Starter 299 Stars</span><span>Growth 999 Stars</span><span>Scale 2,499 Stars</span></p><ul><li>Credits pay for messages, from 1 credit each.</li><li>If Ton'y cannot answer, that message is not charged.</li><li>Your ad budget is separate: 1 TON in, 1 TON of ad budget.</li></ul></div>
<div>{own}<h3>On your own</h3><p class="snap__p"><span>Your time</span><span>Your ad budget</span></p><ul><li>No credits for an assistant.</li><li>You pay with the hours you spend on planning and reports.</li><li>You still need a budget for the ads.</li></ul></div></div>
<div class="choose"><article><h3>Choose Ton'y when you...</h3><ul><li>Already spend your day in Telegram.</li><li>Want suggestions and a second opinion.</li><li>Need several ad texts to choose from.</li><li>Prefer one message a day over checking reports.</li></ul></article><article><h3>Go on your own when you...</h3><ul><li>Know Telegram Ads well already.</li><li>Want to set every detail by hand.</li><li>Have the time for each step.</li><li>Do not need help with the text.</li></ul></article></div>''')
main += faq([("What is the main difference?", "On your own, you do every step. With Ton'y, you talk it through, check one card and approve it."), ("Do I give up control with Ton'y?", "No. You can change anything on the card, and nothing launches until you approve it."), Q.Q_XP, Q.Q_FREE])
main += cta_star("Try the easier way<br>in Telegram", "Your ads, on autopilot.")
page("compare.html", "Ton'y vs running Telegram Ads on your own | Ton'y Ai", "A fair comparison: planning Telegram Ads by yourself or with Ton'y, the AI ads agent. Features, costs and when to choose each.", main, light=True)

# ---------- pricing ----------
grab = lambda a, b: home[home.index(a):home.index(b, home.index(a))]
main = light_hero("Two balances.<br>They never mix.", "Credits pay for the AI and you buy them with Telegram Stars. TON pays for the ads.", crumbs(("Pricing", "")), button="")
main += '<section class="section section_first"><div class="container rise">' + grab('<div class="packs">', '<p class="note"><b>Coming soon') + "</div></section>"
main += sec(head("Teles versions", "Choose how deep Ton'y thinks", "Switch between three versions, depending on the question.") + gcards([("bolt", "Teles V1", "Fast. 1 credit per message. Good for short questions and small edits."), ("sliders", "Teles V2", "Balanced, and the default. 3 credits per message."), ("spark", "Teles V3", "Deepest. 8 credits per message. For questions that need more thought.")]))
main += sec(head("Fair by design", "When you are not charged") + gcards([("chat", "No answer, no charge", "If Ton'y cannot answer, that message is not charged."), ("image", "No image, no charge", "An image is charged only when it is made. Ad images are coming soon for everyone.")], 2))
main += sec(head("Coming soon", "What we are adding next") + '<div class="soon">' + "".join(f'<article><span class="label label_soon">Coming soon</span><h3>{h}</h3><p>{p}</p></article>' for h, p in [("Monthly plans", "Lite, Pro and Pro Max."), ("Referral programme", "Rewards for inviting friends."), ("Ad images for everyone", "In testing now.")]) + "</div>", "section_grey")
main += faq([Q.Q_FREE, Q.Q_TON, ("Does a TON deposit give credits?", "No. TON goes to your ad budget only."), ("How do I buy credits?", "With Telegram Stars."), ("What do monthly plans cost?", "They are coming soon. We will share the prices when they open."), Q.Q_HELP])
main += cta_star("Start with one message")
page("pricing.html", "Pricing: credits and TON ad budget | Ton'y Ai", "Credit packs from 299 Telegram Stars. Messages cost 1, 3 or 8 credits. 1 TON deposited adds 1 TON to your ad budget.", main, light=True)

# ---------- guides ----------
gc = list(dict.fromkeys(g["cat"] for g in G))
chips = f'<div class="chips filter" role="group" aria-label="Category"><button aria-pressed="true" data-filter="">All</button>' + "".join(f'<button aria-pressed="false" data-filter="{c}">{c}</button>' for c in gc) + "</div>"
main = f'<section class="blog"><div class="container"><h1>Guides</h1><div data-filterable>{chips}<div class="posts posts_grey">{"".join(guide_card(g, "h2") for g in G)}</div></div></div></section>'
main += cta_star("Your AI ads agent inside<br>Telegram. Meet Ton'y.") + faq([Q.Q_XP, Q.Q_INSTALL, Q.Q_SPEND, Q.Q_FREE, Q.Q_LANG])
page("guides.html", "Guides: plan better Telegram ads | Ton'y Ai", "Short, practical guides to planning Telegram ads with Ton'y: first campaign, brief, targeting, approval, credits, TON and results.", main, light=True)


def render(body):
    out, toc = "", []
    for k, *v in body:
        if k in ("h2", "h3"):
            i = re.sub(r"[^a-z0-9]+", "-", v[0].lower()).strip("-")
            toc.append((k, i, v[0])); out += f'<{k} id="{i}">{v[0]}</{k}>'
        elif k == "p":
            out += f"<p>{t(v[0])}</p>"
        elif k in ("ul", "ol"):
            out += f"<{k}>" + "".join(f"<li>{t(x)}</li>" for x in v[0]) + f"</{k}>"
        elif k == "prompt":
            out += f'<figure class="example"><figcaption>{I("chat")}Example message</figcaption><blockquote>{v[0]}</blockquote></figure>'
        elif k == "table":
            out += '<div class="tablebox"><table><thead><tr>' + "".join(f'<th scope="col">{x}</th>' for x in v[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in v[1]) + "</tbody></table></div>"
    return out, '<nav class="toc" aria-label="Contents"><h2>Contents</h2><ul>' + "".join(f'<li class="toc_{k}"><a href="#{i}">{n}</a></li>' for k, i, n in toc) + "</ul></nav>"


for n, g in enumerate(G):
    body, toc = render(g["body"])
    main = f'''<article class="article"><div class="container">{crumbs(("Guides", "guides.html"), (g["title"], ""))}<header><div><p>{g["cat"]}</p><h1>{g["title"]}</h1></div><img src="@/assets/img/{g["img"]}.webp" width="1212" height="684" alt=""></header>
<div class="article__in">{toc}<div class="prose">{body}<p class="prose__cta">{btn()}</p></div><aside class="promo"><div>{APP}</div><h2>Your ads,<br>on autopilot.</h2><p>Tell Ton'y what you want to promote.</p><ul><li>{I("check")}Suggests targeting</li><li>{I("check")}Writes the ad</li><li>{I("check")}Waits for your approval</li></ul>{btn("Open Ton'y")}</aside></div></div></article>'''
    main += faq(g["faq"]) + sec(head("", "More guides", left=True) + '<div class="posts posts_grey">' + "".join(guide_card(G[(n + k) % len(G)]) for k in (1, 2, 3)) + "</div>") + cta_star("Plan it with Ton'y,<br>one message at a time")
    page(f"guides/{g['slug']}.html", f"{g['title']} | Ton'y Ai", g["desc"], main, light=True)

# ---------- privacy (this website only) ----------
body, toc = render([
    ("h2", "1. What this page covers"), ("p", "This page is about this website only. It does not cover the Ton'y app or the bot inside Telegram. If you have a question about data in the app, " + content.HUMAN[0].lower() + content.HUMAN[1:]),
    ("h2", "2. What this website collects"), ("p", "This website has no sign-up, no forms and no payment. It does not use analytics or advertising trackers."),
    ("h2", "3. Cookies"), ("p", "This website does not set cookies."),
    ("h2", "4. Hosting"), ("p", "To show you a page, the company that hosts this website receives technical details from your browser, such as your IP address. That is how every website works."),
    ("h2", "5. Links to Telegram and other sites"), ("p", "Buttons on this website open Telegram and telesads.org. Those services have their own rules and privacy policies."),
    ("h2", "6. Who is responsible"), ("p", "This website is made by Teles Ads. " + content.HUMAN)])
page("privacy.html", "Privacy on this website | Ton'y Ai", "What this website collects and does not collect: no sign-up, no trackers and no cookies.",
     f'<section class="legal"><div class="container legal__in"><div class="prose"><h1>Privacy on this website</h1><p class="legal__date">Last updated: December 23, 2026</p>{body}</div>{toc}</div></section>', light=True)

# ---------- 404: absolute addresses, because it can appear at any depth ----------
page("404.html", "Page not found | Ton'y Ai", "This page does not exist.",
     f'<section class="section star-cta lost"><img class="blur-star" src="@/assets/img/star-blur.webp" alt="" width="700" height="700"><div class="container">{APP}<h1>Page not found</h1><div class="btns">{btn("Home", "button_light", "@/index.html", "")}{btn()}</div></div></section>', light=True, prefix="/")

if SITE:
    urls = "".join(f"<url><loc>{SITE}/{'' if u == 'index.html' else u}</loc></url>" for u in written if u != "404.html")
    open(ROOT + "/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(ROOT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print(len(written), "pages")
