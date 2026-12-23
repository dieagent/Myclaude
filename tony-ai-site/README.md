# Ton'y Ai website

33 pages for Ton'y Ai, the AI ads agent for Telegram. The finished site is plain HTML, CSS and JavaScript with no libraries.
All copy comes from `TONY-AI-INFO.md`. The chats are examples.

## Pages

| Address | Page |
|---|---|
| `index.html` | Home |
| `product.html` | How Ton'y works |
| `solutions.html`, `solutions/` | All solutions, plus channel owners, founders, traders, agencies, community managers, beginners |
| `features.html`, `features/` | Feature catalogue with search, plus one page for each of the 12 features |
| `compare.html` | Ton'y or on your own |
| `pricing.html` | Credits, TON, coming soon |
| `guides.html`, `guides/` | All guides, plus six articles |
| `privacy.html` | Privacy on this website only (not the app) |
| `404.html` | Page not found |

## Change something

The header, footer and shared sections are written once. Edit the files in `build/`, then run `python3 build/build.py` (Python 3, nothing to install). It writes every page again, so do not edit the finished `.html` files by hand.

| File | What it holds |
|---|---|
| `build/content.py` | Text of the solutions, features and guides |
| `build/build.py` | Page layouts, and the text of the other pages |
| `build/lib.py` | Header, footer, shared sections, `SITE` address |
| `build/home.html` | Home page content |
| `css/style.css`, `css/pages.css` | Styles. Brand colours are the variables at the top of `style.css` |
| `js/main.js` | Menu, tabs, search, filters, sliders, FAQ, motion |
| `assets/` | Logo, artwork (editable SVG in `assets/source/`), fonts with their licences |
| `tony-site-code.txt` | All source code in one text file |

## Put it online

1. Set `SITE` in `build/lib.py` to the address, for example `https://example.com`, and run the build. This adds full share-image addresses, canonical links, `sitemap.xml` and `robots.txt`.
2. Upload the folder to any static host, with `index.html` at the root of the domain. `build/`, `assets/source/` and the `.txt` do not need to go online.

## Update at launch

Search `build/` for `coming soon`, `launching soon`, `in beta`, `In beta`, `in testing` and `December`, change the text, and run the build.

## Still needed from the team

- Terms of use, and a privacy policy for the app itself
- Prices of the monthly plans, when they open
