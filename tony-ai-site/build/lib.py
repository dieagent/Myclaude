"""Shared parts of the Ton'y Ai website: header, footer and every reusable section."""
import html, json, os, re

import compare
import i18n

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOT = "https://t.me/TonyadAi"
SITE = ""  # The final address, e.g. "https://example.com". When set, canonical links and sitemap.xml are added.
LIVE = False  # Set to True when live campaign launch is open. Changes the button and the wording of the comparison pages.
BLOG_TRANSLATED = False  # Set to True when the blog texts are in build/i18n/*.txt. The blog is then built in every language.
LEGAL = [("Privacy", "privacy.html"), ("Cookies", "cookies.html")]  # Links at the bottom of every page. Add new legal pages here.

ICONS = json.load(open(HERE + "/icons.json"))
LOGO = open(HERE + "/logo.svg").read()

SOLUTIONS = []  # filled by content.py: (slug, icon, name, short, ...)
FEATURES = []
GUIDES = []
POSTS = []  # filled by blog.py


def live(s):
    """{before launch||after launch} in copy."""
    return re.sub(r"\{([^{}]*?)\|\|([^{}]*?)\}", lambda m: m.group(2 if LIVE else 1), s)


def I(name, cls=""):
    return f'<svg class="i{" " + cls if cls else ""}" aria-hidden="true"><use href="#i-{name}"/></svg>'


AV = f'<span class="ava" aria-hidden="true">{I("star")}</span>'
APP = f'<span class="app" aria-hidden="true">{I("star")}</span>'


def t(s):
    """**bold** and [icon] in copy."""
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\[(\w+)\]", lambda m: I(m.group(1)) if m.group(1) in ICONS else m.group(0), s)


def btn(text="Open Ton'y in Telegram", cls="button_primary", href=BOT, icon="tg"):
    return f'<a class="button {cls}" href="{href}">{I(icon) if icon else ""}<span>{text}</span></a>'


def sec(inner, cls="", id=""):
    return f'\n<section class="section {cls}"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="container rise">{inner}</div></section>'


def head(eye, title, sub="", button="", left=False):
    l = " left" if left else ""
    return (f'<div class="head{l}">' + (f'<p class="eyebrow{l}">{eye}</p>' if eye else "") + f'<h2 class="{l.strip()}">{title}</h2>'
            + (f'<p class="lead{"" if left else " lead_center"}">{t(sub)}</p>' if sub else "") + (f'<div class="head__btn">{button}</div>' if button else "") + "</div>")


def chat(msgs, cls="", title=""):
    """me: / bot: / day: / buttons: lines become a Telegram-style chat."""
    out = f'<p class="chat__title">{title}</p>' if title else ""
    for m in msgs:
        k, v = m.split(":", 1)
        if k == "me":
            out += f'<p class="c-me pop">{t(v)}</p>'
        elif k == "day":
            out += f'<p class="c-day pop">{v}</p>'
        elif k == "buttons":
            out += '<p class="c-btns pop">' + "".join(f"<span>{t(b)}</span>" for b in v.split("|")) + "</p>"
        else:
            out += f'<div class="c-line pop">{AV}<div class="c-bot">' + "".join(f"<p>{t(x)}</p>" for x in v.split("|")) + "</div></div>"
    return f'<div class="art chat {cls}"><div class="chat__in">{out}</div></div>'


def gcards(items, cols=3, cls=""):
    return f'<div class="gcards gcards_{cols} {cls}">' + "".join(
        f'<article class="gcard">{I(i) if i else ""}<h3>{h}</h3><p>{t(p)}</p></article>' for i, h, p in items) + "</div>"


def steps(eye, title, items, sub="", button=None):
    li = "".join(f'<li><span class="steps__num">{n}</span><div><h3>{I(i)}{h}</h3><p>{t(p)}</p></div></li>' for n, (i, h, p) in enumerate(items, 1))
    return (f'\n<section class="section steps"><img class="blur-star" src="@/assets/img/star-blur.webp" alt="" width="700" height="700" loading="lazy">'
            f'<div class="container rise steps__in"><div class="steps__side">{head(eye, title, sub, button or btn(), left=True)}</div><ol class="steps__list">{li}</ol></div></section>')


def work(items):
    out = ""
    for n, (label, title, text, bullets, msgs) in enumerate(items, 1):
        out += (f'<article class="work"><div class="work__text"><p class="work__tag"><b>{n}</b><span>{label}</span></p><h3>{title}</h3><p class="lead">{t(text)}</p><ul>'
                + "".join(f"<li>{I('spark')}{t(b)}</li>" for b in bullets) + f'</ul></div>{chat(msgs)}</article>')
    return f'<div class="works">{out}</div>'


def media(items):
    """White cards with a chat on one side and text on the other."""
    return '<div class="medias">' + "".join(
        f'<article class="media">{chat(m)}<div class="media__text"><h3>{ic}{h}</h3><p>{t(p)}</p>{"<ul>" + "".join(f"<li>{t(x)}</li>" for x in lab) + "</ul>" if lab else ""}</div></article>'
        for ic, h, p, lab, m in items) + "</div>"


def cta_night(title="Still have questions? Just ask", text="Our team answers on Telegram, or open Ton'y and tell it what you want to promote.", button=None):
    return (f'\n<section class="section section_cta"><div class="container rise"><div class="cta cta_night"><div><h2>{title}</h2><p class="cta__text">{t(text)}</p></div>'
            f'<div class="cta__side">{button or btn("Message Ton&#39;y", "button_glass")}<ul><li>{I("check")}Works inside Telegram</li><li>{I("check")}You approve every launch</li><li>{I("check")}English and Hindi</li></ul></div></div></div></section>')


def cta_center(title, second=("View all solutions", "@/solutions.html")):
    return (f'\n<section class="section section_cta"><div class="container rise"><div class="cta cta_bright cta_center"><h2>{title}</h2><div class="btns">{btn(cls="button_glass")}{btn(second[0], "button_ghost", second[1], "")}</div></div></div></section>')


def cta_star(title, text="", button=None):
    return (f'\n<section class="section star-cta"><img class="blur-star" src="@/assets/img/star-blur.webp" alt="" width="700" height="700" loading="lazy"><div class="container rise">{APP}<h2>{title}</h2>'
            + (f"<p>{text}</p>" if text else "") + f"{button or btn()}</div></section>")


def faq(items, title="FAQ", opened=False):
    """opened=True shows the answers from the start; they can still be folded."""
    page_faq.extend(items)
    state, cls = ("true", " is-open") if opened else ("false", "")
    return ('\n<section class="section section_faq" id="faq"><div class="container rise"><h2 class="left">' + title + '</h2><div class="faq">' + "".join(
        f'<div class="faq__item"><h3><button aria-expanded="{state}" aria-controls="a{i}">{q}{I("plus")}</button></h3><div class="faq__a{cls}" id="a{i}"><p>{a}</p></div></div>'
        for i, (q, a) in enumerate(items)) + "</div></div></section>")


page_faq = []
page_crumbs = []


def guide_card(g, tag="h3"):
    return (f'<article class="post" data-cat="{g["cat"]}"><img src="@/assets/img/{g["img"]}.webp" width="1212" height="684" alt="" loading="lazy"><div class="post__body"><{tag}><a class="cover" href="@/guides/{g["slug"]}.html">{g["title"]}</a></{tag}>'
            f'<p>{g["desc"]}</p><p class="post__meta">{g["cat"]}</p></div></article>')


def guides(slugs, title="From the Ton'y guides"):
    pick = [g for s in slugs for g in GUIDES if g["slug"] == s]
    return sec(head("Guides", title, left=True) + '<div class="posts">' + "".join(map(guide_card, pick)) + "</div>", "section_grey")


def facts(items):
    return '<dl class="facts">' + "".join(f"<div><dt>{l}</dt><dd>{n}</dd></div>" for n, l in items) + "</dl>"


def tiles(eye="Features", title="Everything Ton'y can do", sub="Twelve features, one conversation. Tap any of them to see how it works."):
    half = len(FEATURES) // 2
    row = lambda fs, hide: "".join(f'<li><a href="@/features/{f["slug"]}.html"{" tabindex=-1" if hide else ""}><span>{I(f["icon"])}</span>{f["name"]}</a></li>' for f in fs)
    rows = "".join(f'<div class="tiles__row"><ul>{row(fs, 0)}</ul><ul aria-hidden="true">{row(fs, 1)}</ul></div>' for fs in (FEATURES[:half], FEATURES[half:]))
    return (f'\n<section class="section section_violet section_clip"><div class="container rise">{head(eye, title, sub)}</div><div class="tiles">{rows}</div>'
            f'<div class="container tiles__btn">{btn("See all features", "button_white", "@/features.html", "")}</div></section>')


def others(current=""):
    at = next((n for n, s in enumerate(SOLUTIONS) if s["slug"] == current), 0)
    near = [SOLUTIONS[(at + n) % len(SOLUTIONS)] for n in range(1, 7)]
    li = "".join(f'<li><a href="@/solutions/{s["slug"]}.html"><span>{I(s["icon"])}</span><b>{s["name"]}<small>{s["tag"]}</small></b></a></li>' for s in near)
    return sec(head("Other solutions", "Ton'y works for every kind of promoter", "Same agent, different goal. Pick the one closest to yours.") + f'<ul class="others">{li}</ul><p class="others__all"><a class="textlink" href="@/solutions.html">All solutions {I("arrow")}</a></p>')


def crumbs(*items):
    page_crumbs[:] = [("Home", "index.html"), *items]
    li = f'<li><a href="@/index.html">{I("star")}Home</a></li>' + "".join(
        f'<li><a href="@/{u}">{n}</a></li>' if u else f'<li aria-current="page">{n}</li>' for n, u in items)
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{li}</ol></nav>'


# ---------- page shell ----------
LANGS = "<!--langs-->"  # replaced for every page and language in finish()


def nav():
    sol = "".join(f'<li><a href="@/solutions/{s["slug"]}.html">{s["name"]}</a></li>' for s in SOLUTIONS)
    fea = "".join(f'<li><a href="@/features/{f["slug"]}.html">{f["name"]}</a></li>' for f in FEATURES)
    drop = lambda name, inner, wide="": f'<li class="has-panel"><button class="site-nav__top" aria-expanded="false">{name}{I("chev")}</button><div class="panel{wide}"><ul>{inner}</ul></div></li>'
    return ("<ul>" + drop("Product", '<li><a href="@/product.html">How Ton\'y works</a></li><li><a href="@/compare.html">Compare</a></li>')
            + drop("Solutions", sol + '<li><a class="more" href="@/solutions.html">All solutions</a></li>', " panel_wide")
            + drop("Features", fea + '<li><a class="more" href="@/features.html">All features</a></li>', " panel_wide")
            + '<li><a class="site-nav__top" href="@/pricing.html">Pricing</a></li><li><a class="site-nav__top" href="@/guides.html">Guides</a></li><li><a class="site-nav__top" href="@/blog.html">Blog</a></li>' + LANGS + "</ul>")


def footer():
    ul = lambda items, cls="": f"<ul{cls}>" + "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in items) + "</ul>"
    sol = [(s["name"], f'@/solutions/{s["slug"]}.html') for s in SOLUTIONS[:8]] + [("Show all", "@/solutions.html")]
    fea = [(f["name"], f'@/features/{f["slug"]}.html') for f in FEATURES[:8]] + [("Show all", "@/features.html")]
    com = [(f"Ton'y vs {compare.P[c].get('link', compare.P[c]['name'])}", f"@/compare/tony-vs-{c}.html") for c in compare.ORDER]
    return f'''<footer class="site-footer"><div class="container"><div class="site-footer__main">
<div class="site-footer__brand"><a class="logo" href="@/index.html" aria-label="Ton'y Ai home">{LOGO.replace("eyes-h", "eyes-f").replace(" mark_live", "")}<span>Ton'y</span></a><p class="made">Made by <a href="https://telesads.org">Teles Ads</a></p><div class="social"><a href="{BOT}" aria-label="Open the Ton'y bot">{I("chat")}</a><a href="https://t.me/AiTeles">{I("tg")}Telegram channel</a></div></div>
<nav class="site-footer__nav" aria-label="Footer">
<div><h2>Product</h2>{ul([("How Ton'y works", "@/product.html"), ("Pricing", "@/pricing.html"), ("Guides", "@/guides.html"), ("Blog", "@/blog.html")])}<h2><a href="@/compare.html">Compare</a></h2>{ul(com[:8])}{ul(com[8:], ' class="foot-more" id="foot-more"')}<button class="foot-btn" aria-expanded="false" aria-controls="foot-more" data-more="Show more" data-less="Show less"><span>Show more</span>{I("arrow")}</button></div>
<div><h2>Solutions</h2>{ul(sol)}<h2>Support</h2>{ul([("@Irugy", "https://t.me/Irugy"), ("@Teiead", "https://t.me/Teiead")])}<h2>Teles Ads</h2>{ul([("telesads.org", "https://telesads.org"), ("@TelesAds", "https://t.me/TelesAds"), ("@AiTeles", "https://t.me/AiTeles")])}</div>
<div><h2>Features</h2>{ul(fea)}</div></nav></div>
<p class="site-footer__copy"><!--legal--><!--langlinks--><span>© 2026 Teles Ads. Founded by Shah Tosif. Ton'y is in beta.</span></p></div></footer>'''


def clean(path):
    """compare/x.html becomes compare/x, index.html becomes the root."""
    return "" if path == "index.html" else re.sub(r"\.html$", "", path)


written = []


def page(path, title, desc, main, light=False, prefix=None, image="og.png", extra_ld=None):
    esc = lambda s: html.escape(s, quote=True).replace("&#x27;", "'")
    ld = [{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Ton'y Ai", "applicationCategory": "BusinessApplication", "operatingSystem": "Telegram", "url": BOT, "inLanguage": ["en", "hi"],
           "publisher": {"@type": "Organization", "name": "Teles Ads", "url": "https://telesads.org", "founder": {"@type": "Person", "name": "Shah Tosif"}, "sameAs": ["https://t.me/TelesAds", "https://t.me/AiTeles"]}}] if path == "index.html" else []
    ld += extra_ld or []
    if page_faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in page_faq]})
    page_faq.clear()
    if page_crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": n, "name": re.sub("<[^>]+>", "", name), **({"item": f"{SITE}/{clean(u or path)}"} if SITE else {})} for n, (name, u) in enumerate(page_crumbs, 1)]})
        page_crumbs.clear()
    body = f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header{" is-dark" if light else ""}" id="top"><div class="container site-header__bar"><a class="logo" href="@/index.html" aria-label="Ton'y Ai home">{LOGO}<span>Ton'y</span></a>
<nav class="site-nav" id="site-nav" aria-label="Main">{nav()}</nav>
<div class="site-header__actions"><a class="site-header__cta" href="{BOT}"><span>Open Ton'y</span>{I("arrow")}</a><button class="burger" aria-expanded="false" aria-controls="site-nav" aria-label="Menu">{I("menu")}{I("close")}</button></div></div></header>
<main id="main">{main}</main>
{footer()}'''
    used = sorted(set(re.findall(r"#i-(\w+)", body)) | {"globe", "chev"})
    sprite = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(ICONS[u] for u in used) + "</svg>"
    og = f"{SITE}/assets/img/{image}" if SITE else f"@/assets/img/{image}"
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="{"#ffffff" if light else "#4e24de"}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ton'y Ai">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<!--canonical-->
<link rel="icon" href="@/assets/logo/tony-app.svg" type="image/svg+xml">
<link rel="icon" href="@/assets/logo/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="@/assets/logo/apple-touch-icon.png">
<link rel="preload" href="@/assets/fonts/instrument-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="@/css/style.css">
<link rel="stylesheet" href="@/css/pages.css">
{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""}
</head>
<body>
{sprite}
{body}
<script src="@/js/main.js"></script>
</body>
</html>
'''
    raw[path] = out
    save(path, finish(out, path, prefix=prefix))
    written.append(path)


raw = {}
NAMES = {"en": "English", "hi": "हिन्दी", "ru": "Русский", "tr": "Türkçe"}
english_only = lambda path: path == "404.html" or path.startswith("blog") and not BLOG_TRANSLATED


def finish(out, path, lang="en", prefix=None):
    """Turns a page into its final form for one language: addresses, language menu, canonical links."""
    p = prefix if prefix is not None else "../" * path.count("/")
    root = p if lang == "en" else p + "../"  # assets and the blog are shared by all languages
    # Pages that exist only in English link to the home page of the other languages.
    to = lambda l: (root + ("" if l == "en" else l + "/")) + (path if not english_only(path) else "blog.html" if l == "en" and path != "404.html" else "index.html")
    cur = lambda l: ' aria-current="true"' if l == lang else ""
    items = "".join(f'<li><a href="{to(l)}" lang="{l}" hreflang="{l}"{cur(l)}>{n}</a></li>' for l, n in NAMES.items())
    out = out.replace("<!--langs-->", f'<li class="has-panel lang"><button class="site-nav__top" aria-expanded="false" aria-label="{i18n.say("Language", lang)}: {NAMES[lang]}">{I("globe")}<span>{NAMES[lang]}</span>{I("chev")}</button><div class="panel"><ul>{items}</ul></div></li>')
    out = out.replace("<!--legal-->", "".join(f'<a href="@/{u}">{i18n.say(t, lang)}</a>' for t, u in LEGAL))
    out = out.replace("<!--langlinks-->", '<span class="langs">' + "".join(f'<a href="{to(l)}" lang="{l}" hreflang="{l}"{cur(l)}>{n}</a>' for l, n in NAMES.items()) + "</span>")
    full = lambda l: f"{SITE}/" + ("" if l == "en" else l + ("/" if path != "index.html" else "")) + clean(path)
    canon = f'<link rel="canonical" href="{full(lang)}"><meta property="og:url" content="{full(lang)}">' if SITE else ""
    if SITE and not english_only(path):
        canon += "".join(f'<link rel="alternate" hreflang="{l}" href="{full(l)}">' for l in NAMES) + f'<link rel="alternate" hreflang="x-default" href="{full("en")}">'
    out = out.replace("<!--canonical-->", canon)
    out = re.sub(r'"@/(assets|css|js' + ("" if BLOG_TRANSLATED else "|blog") + ")", lambda m: f'"{root}{m[1]}', out).replace('"@/', f'"{p}').replace("’", "'")
    if SITE:  # links without .html, the same as the canonical addresses
        out = re.sub(r'href="((?:\.\./)*|/)([\w/-]+)\.html(#[^"]*)?"', lambda m: f'href="{(m[1] or "") + re.sub("(^|/)index$", lambda k: k[1], m[2]) or "./"}{m[3] or ""}"', out)
    return out


def save(path, out):
    f = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w").write(out)
