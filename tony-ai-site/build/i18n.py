"""Translations. build/i18n/<language>.txt holds two lines per text: the English one and the translation, then an empty line.
Texts keep their marks: <b>, <a>, <br> and {i} (an icon). A page text without a translation stays English and is listed in missing.json."""
import json, os, re

LANGS = ["hi", "ru", "tr"]
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n")
INLINE = {"b", "a", "br", "i", "em", "strong", "small", "code"}
ATTRS = "aria-label|placeholder|alt|title|data-l|data-more|data-less"
KEEP = re.compile(r"^(?:[\W\d_]*|@\w+|telesads\.org|Ton'y(?: Ai)?|Teles V\d|Telegram Stars|TON|CPM|CTR|V\d|A\.|B\.|[a-z]|\d+/\d+|(?:Ton'y vs )?(?:ChatGPT|Claude|Gemini|Mira|Grok|Jasper|Copilot|Perplexity|DeepSeek|Higgsfield|Zapier|OpenClaw|Poke|Lindy|Viktor|Folk|Telegram Ads Manager))$")


def load(lang):
    f = os.path.join(DIR, lang + ".txt")
    if not os.path.exists(f):
        return {}
    out = {}
    for n, block in enumerate(open(f).read().strip().split("\n\n")):
        lines = block.split("\n")
        assert len(lines) == 2, f"{lang}.txt, text {n + 1}: two lines expected: {block[:90]}"
        out[lines[0]] = lines[1]
    out.update({plain(k): plain(v) for k, v in list(out.items()) if "<" in k or "{i}" in k})
    return out


plain = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s.replace("<br>", " ")).replace("{i}", "")).strip()
flat = lambda s: re.sub(r"<[^>]+>", "", s).replace("{i}", "")
WORDS = {}
say = lambda s, lang: s if lang == "en" else words(lang).get(s, s)


def words(lang):
    if lang not in WORDS:
        d = load(lang)
        d.update({flat(k): flat(v.replace("<br>", " ")) for k, v in list(d.items())})
        WORDS[lang] = d
    return WORDS[lang]


TOKEN = re.compile(r"<!--.*?-->|<svg\b.*?</svg>|<(?:script|style)\b.*?</(?:script|style)>|<[^>]+>|[^<]+", re.S)
name = lambda t: (re.match(r"</?([a-z0-9]+)", t) or [0, ""])[1]


def pieces(tokens):
    """Cuts a run of text and inline tags into parts whose tags are complete. Returns (start, end) pairs."""
    text = [n for n, t in enumerate(tokens) if t[0] != "<" and t.strip()]
    if not text:
        return []
    a, b = text[0], text[-1] + 1
    inner = lambda n: [t for t in tokens[a:n] if t[0] == "<" and name(t) not in ("svg", "br")]
    # include tags that open before the first word and close inside, and the other way round
    def balance(lo, hi):
        stack, need_open = [], 0
        for t in tokens[lo:hi]:
            if t[0] != "<" or name(t) in ("svg", "br"):
                continue
            if t[1] == "/":
                if stack: stack.pop()
                else: need_open += 1
            else:
                stack.append(t)
        return need_open, len(stack)
    for _ in range(12):
        o, c = balance(a, b)
        if not o and not c:
            return [(a, b)]
        if o:
            lo = a - 1
            while lo >= 0 and not (tokens[lo][0] == "<" and tokens[lo][1] != "/" and name(tokens[lo]) not in ("svg", "br")): lo -= 1
            if lo < 0: break
            a = lo
        elif c:
            hi = b
            while hi < len(tokens) and tokens[hi][:2] != "</": hi += 1
            if hi >= len(tokens): break
            b = hi + 1
    return [(n, n + 1) for n in text]


def translate(html, lang):
    d, gaps, out, run = words(lang), [], [], []

    def look(s):
        s2 = s.replace("&amp;", "&").replace("&#39;", "'")
        if s2 in d: return d[s2]
        if not KEEP.match(s2): gaps.append(s2)
        return s

    def flush():
        pos = 0
        for a, b in pieces(run):
            out.extend(run[pos:a]); part = run[a:b]; pos = b
            tags, key = [], ""
            for t in part:
                if t[0] != "<": key += t
                elif name(t) == "svg": tags.append(t); key += "{i}"
                elif name(t) == "br": key += "<br>"
                elif t[1] == "/": key += f"</{name(t)}>"
                else: tags.append(t); key += f"<{name(t)}>"
            lead, tail = re.match(r"\s*", key)[0], re.search(r"\s*$", key)[0]
            core = re.sub(r"\s+", " ", key.strip()); new = look(core)
            if new == core: out.append("".join(part)); continue
            it = iter(tags)
            new = re.sub(r"\{i\}|<(?!br|/)[a-z]+>", lambda m: next(it), new)
            assert next(it, None) is None, (lang, core)
            out.append(lead + new + tail)
        out.extend(run[pos:]); run.clear()

    for t in TOKEN.findall(html):
        if t[0] != "<" or name(t) in INLINE or (t.startswith("<svg") and "<use" in t):
            if t[0] == "<" and t[1] != "/": t = attrs(t, look)
            run.append(t)
            continue
        flush()
        if t.startswith('<script type="application/ld+json">'):
            t = ld(t, look, lang)
        elif t[1] not in "/!":
            t = attrs(t, look)
        out.append(t)
    flush()
    res = "".join(out)
    return res.replace('<html lang="en">', f'<html lang="{lang}">'), gaps


def attrs(t, look):
    if t.startswith("<meta") and re.search(r'(?:name="description"|property="og:(?:title|description)")', t):
        return re.sub(r'content="([^"]*)"', lambda m: f'content="{look(m[1])}"', t)
    return re.sub(rf'\b({ATTRS})="([^"]+)"', lambda m: f'{m[1]}="{look(m[2])}"', t)


def ld(t, look, lang):
    data = json.loads(re.search(r">(.*)<", t, re.S)[1])

    def walk(x, key=""):
        if isinstance(x, dict): return {k: lang if k == "inLanguage" and x.get("@type") == "BlogPosting" else walk(v, k) for k, v in x.items()}
        if isinstance(x, list): return [walk(v, key) for v in x]
        if key in ("name", "text", "headline", "description") and x not in ("Teles Ads", "Shah Tosif"): return look(x)
        return x
    return '<script type="application/ld+json">' + json.dumps(walk(data), ensure_ascii=False) + "</script>"
