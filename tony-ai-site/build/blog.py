"""Reads the articles in build/blog/*.txt. One article looks like this:

=== address | Category | icon | Title
D: description for Google and the cards
Normal text. **bold** and [link](guides/targeting.html). A line is a paragraph.
## Heading        ### Smaller heading
- list            1. numbered list
> an example or a message (lines together become one box)
| a | b |         (first row is the head of the table)
Q: question
A: answer

The cover is assets/img/blog/<address>.webp (1000 x 564)."""
import glob, os, re
import lib

DATE, DATE_TEXT = "2026-12-24", "December 24, 2026"


def inline(s):
    return re.sub(r"\[([^\]]+)\]\((\S+?)\)", lambda m: f'<a href="{m[2] if m[2].startswith("http") else "@/" + m[2]}">{m[1]}</a>', s)


def parse(text):
    head, *lines = text.strip().split("\n")
    slug, cat, icon, title = (x.strip() for x in head.split("|"))
    post = dict(slug=slug, cat=cat, icon=icon, title=title, desc="", body=[], faq=[], minutes=max(1, round(len(text.split()) / 200)))
    kind = lambda l: next((k for k, p in (("ul", r"- "), ("ol", r"\d+\. "), ("prompt", r"> "), ("table", r"\|")) if re.match(p, l)), "p")
    last = ""
    for l in lines:
        l = inline(l.strip())
        if not l:
            last = ""
        elif l.startswith("D: "):
            post["desc"] = l[3:]
        elif l.startswith("Q: "):
            post["faq"].append([l[3:], ""])
        elif l.startswith("A: "):
            post["faq"][-1][1] = l[3:]
        elif l.startswith("#"):
            post["body"].append(("h3" if l.startswith("###") else "h2", l.lstrip("# "))); last = ""
        else:
            k = kind(l); b = post["body"]
            if k == "p":
                b.append(("p", l))
            elif k == "prompt":
                b[-1] = (k, b[-1][1] + "<br>" + l[2:]) if last == k else b.append((k, l[2:])) or b[-1]
            elif k == "table":
                row = [c.strip() for c in l.strip("|").split("|")]
                b[-1][2].append(row) if last == k else b.append((k, row, []))
            else:
                item = re.sub(r"^(- |\d+\. )", "", l)
                b[-1][1].append(item) if last == k else b.append((k, [item]))
            last = k
    return post


for f in sorted(glob.glob(os.path.join(lib.HERE, "blog", "*.txt"))):
    lib.POSTS += [parse(a) for a in re.split(r"^=== ", open(f).read(), flags=re.M)[1:]]
