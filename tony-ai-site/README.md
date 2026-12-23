# Ton'y Ai website

One-page site for Ton'y Ai, the AI ads agent for Telegram. Plain HTML, CSS and JavaScript: no build step and no libraries.
All copy comes from `TONY-AI-INFO.md`.

| File | What it is |
|---|---|
| `index.html` | The page |
| `css/style.css` | Styles. Brand colours are the variables at the top |
| `js/main.js` | Menu, rolling hero line, tabs, FAQ, scroll motion, logo eyes |
| `assets/logo/` | Star logo: SVG, one-colour SVG, PNG, circle, app icon, favicon |
| `assets/img/` | Hero backgrounds, step artwork, share image (`og.png`) |
| `assets/source/` | Editable SVG sources of the step artwork |
| `assets/fonts/` | Instrument Sans and Inter, with their open font licences |
| `tony-site-code.txt` | All the code in one text file |

## Put it online

Upload the whole folder to any static host, with `index.html` at the root.

When the domain is chosen, edit the `<head>` of `index.html`: make `og:image` a full address, and add `og:url` and `<link rel="canonical">`.

## Update at launch

- Hero: "in beta" and "25-28 December, planned launch"
- "How it works", step 3: "Live launch: launching soon"
- Founders tab and credit table: ad images "coming soon"
- Below pricing: monthly plans and referral programme "coming soon"
- Footer: "Ton'y is in beta"
