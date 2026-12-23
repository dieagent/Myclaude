# Ton'y Ai website

51 pages for Ton'y Ai, the AI ads agent for Telegram. The finished site is plain HTML, CSS and JavaScript with no libraries.
All copy comes from `TONY-AI-INFO.md`. The chats are examples.

## Pages

| Address | Page |
|---|---|
| `index.html` | Home |
| `product.html` | How Ton'y works |
| `solutions.html`, `solutions/` | All solutions, plus channel owners, founders, traders, agencies, community managers, beginners |
| `features.html`, `features/` | Feature catalogue with search, plus one page for each of the 12 features |
| `compare.html`, `compare/` | Comparison hub, plus 18 pages: Ton'y vs ChatGPT, Claude, Gemini and so on |
| `pricing.html` | Credits, TON, coming soon |
| `guides.html`, `guides/` | All guides, plus six articles |
| `privacy.html` | Privacy on this website only (not the app) |
| `404.html` | Page not found |

## Change something

The header, footer and shared sections are written once. Edit the files in `build/`, then run `python3 build/build.py` (Python 3, nothing to install). It writes every page again, so do not edit the finished `.html` files by hand.

| File | What it holds |
|---|---|
| `build/content.py` | Text of the solutions, features and guides |
| `build/compare.py` | Text, tables and prices of the comparison pages |
| `build/build.py` | Page layouts, and the text of the other pages |
| `build/lib.py` | Header, footer, shared sections, `SITE` address, `LIVE` switch |
| `build/home.html` | Home page content |
| `css/style.css`, `css/pages.css` | Styles. Brand colours are at the top of `style.css` |
| `js/main.js` | Menu, tabs, search, filters, sliders, FAQ, motion |
| `assets/` | Logo, artwork (editable SVG in `assets/source/`), fonts with their licences |
| `tony-site-code.txt` | All source code in one text file |

## Put it online

1. Set `SITE` in `build/lib.py` to the address, for example `https://example.com`, and run the build. This adds full share-image addresses, canonical links, `sitemap.xml` and `robots.txt`.
2. Upload the folder to a static host, with `index.html` at the root of the domain. With `SITE` set, addresses have no `.html` (`/compare/tony-vs-chatgpt`), so the host must support that. `vercel.json` turns it on for Vercel. `build/`, `assets/source/` and the `.txt` do not need to go online.

## Update at launch

1. Set `LIVE = True` in `build/lib.py`. The comparison pages change from "Get early access" and "at launch" to "Open Ton'y in Telegram" and the live wording.
2. Search `build/` for `coming soon`, `launching soon`, `in beta`, `In beta`, `in testing` and `December`, change the text, and run the build.

## Comparison pages

- Facts were checked on 24 December 2026. Check them again every 3 months in `build/compare.py`, and change the `CHECKED` date only after a real check.
- Each page opens the bot with its own tag, for example `https://t.me/TonyadAi?start=cmp_chatgpt`. Test one in Telegram: the bot must still answer, and record the tag if you want to count visits.
- No logos of other companies. Names in plain text only.

## Still needed from the team

- Terms of use, and a privacy policy for the app itself
- Prices of the monthly plans, when they open
