# TELES ADS website

Static site for TELES ADS. Plain HTML, CSS and JS with no build step. Its layout and motion follow the two26.studio structure, with TELES ADS content, real client results, original illustrations and free fonts.

| Page | What it is |
| --- | --- |
| `index.html` | Home |
| `work.html` | All work: 12 client channels |
| `work-forex-advance.html`, `work-trading-signals.html`, `work-fxtradingvision.html`, `work-quotex.html` | Case studies |
| `about.html` | About |
| `services.html`, `sectors.html`, `contact.html` | Services, sectors, contact with the campaign brief form |
| 11 landing pages (`telegram-advertising.html`, `forex-ads.html`, `quotex-ads.html`…) | SEO pages, same URLs as the old site |
| `blog.html`, `blog/*.html` | Insights hub and 4 articles |
| `404.html` | Not-found page |

- `style.css`: fluid scaling (1rem tracks the viewport against 1440 / 834 / 390px designs), palette, layout
- `main.js`: motion. GSAP 3.13 (ScrollTrigger, SplitText, DrawSVG) and Lenis, loaded from jsDelivr. Each page sets `data-page` on `<body>`.

To preview, run `npx serve telesads-site` and open http://localhost:3000. The site uses clean, root-relative URLs (`/forex-ads`, `/assets/...`), so it must be served from the root of a domain; opening the files directly from disk won't load styles on sub-pages. Every page stays usable without JavaScript, if the CDN fails, and with reduced motion turned on.

## Home

- **Loader:** the logo draws stroke by stroke, then pink and orange strokes wipe away. It's skipped when you move between pages; a reload plays it again.
- **Hero:** the headline rises line by line, pills pop, swirls draw, the illustration pops in and floats.
- **Ribbon marquee:** the stroke draws in on scroll and the text loops along the curve.
- **About:** pinned while each letter sweeps pale → orange → black, with pills popping in.
- **Infinite slider:** drifts on its own, speeds up and follows your scroll direction.
- **Channels we grew:** six real client cards. They open out from a small clip window; on hover a brush stroke reveals the results poster.
- **Services:** a winding line draws as you scroll; each icon expands and its description bubble pops in.
- **Packages:** Premium, Affordable, Expensive and Luxury. Reach figures are labelled as targets, not guarantees.
- **How we think:** a stacked, tilted card deck with a custom up/down cursor.
- **FAQ:** chat bubbles; one is always open.
- **Footer:** the giant wordmark stretches with scroll and springs back.
- **Contact overlay:** a stroke wipes in, the content pops in, the links do kinetic letter hovers.

## Work and case studies

- **`work.html`:** a hero, then all 12 client cards. The four case-study cards open their own page. The other eight open a before/after lightbox.
- **Case pages:** hero image with the result, then "The context", "What we did", service tags, the results (counted up), before/after screenshots and "More work".

Case numbers come from `TELES_ADS_Combined_Client_Growth_Report.md` (Sep 22 – Oct 13, 2026). Each page says member counts are rounded as displayed and growth is approximate. The Quotex quote is the founder's feedback posted in the TELES ADS channel on 4 June 2026.

### Images

| Folder | Contents |
| --- | --- |
| `assets/clients/` | Before/after screenshots per client: `<slug>-before.jpg`, `<slug>-after.jpg` |
| `assets/cases/` | Rendered card images (`card-*`), hover posters (`hover-*`) and case heroes (`hero-*`) |
| `assets/about/real/` | Real visuals for "Behind the work" |

To add a client: put `<slug>-before.jpg` and `<slug>-after.jpg` in `assets/clients/`, make a card image at 900 × 1125, and copy a card block in `work.html`.

## About

- **Hero:** "Small team, big Telegram energy".
- **Story:** "How we started" (August 2024) and "Where we are now". A thick orange line draws through both, then floods the team section orange.
- **Team:** three cards. Clicking one opens a popup that grows out of the card.
- **Behind the work:** two rows of real images moving in opposite directions.
- **House rules 01–04:** sticky stacking cards.
- **We've got range:** every service as a pill that fills orange on hover.

### Still to replace before launch

| File | Use |
| --- | --- |
| `assets/about/team-owner.jpg`, `team-manager.jpg`, `team-member.jpg` | Team photos, 5:6. They are placeholder silhouettes now. |

Change names, roles, handles or bios in the `.team-grid` block of `about.html`.

## Logo

`assets/teles-ads-logo.svg` is the TELES ADS wordmark: monoline letters, with a custom T whose crossbar curls into a loop. The pages use it as an inline SVG symbol (`#logo`), so it takes the text colour.

## Fonts

No paid licences are needed. Both fonts are free on Google Fonts:
- **Bricolage Grotesque**, at its condensed width (75) and weight 800, for headlines. It stands in for MD Nichrome.
- **Inter Tight** for body text. It stands in for Neue Montreal.

## Deploy

**GitHub Pages:** push this folder to the `main` branch of a new repository, then open **Settings → Pages** and set **Source** to **GitHub Actions**. The workflow in `.github/workflows/deploy.yml` publishes the site on every push.

**Netlify:** drag this folder onto https://app.netlify.com/drop.

**Vercel or Cloudflare Pages:** import the repository with no build command, and set the output directory to the repository root.

**Custom domain (telesads.com):** add the domain in your host's settings, then point your DNS at the host as it instructs.

## SEO and AI discoverability

- **Same URLs as the old site:** `/telegram-advertising`, `/forex-ads`, `/quotex-ads`, `/blog/...` and the rest keep their addresses, so existing rankings carry over. Hosts serve `page.html` at `/page` automatically.
- **`robots.txt`:** allows all crawlers, and explicitly welcomes AI crawlers: GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, Applebot-Extended and others.
- **`sitemap.xml`:** all 26 indexable URLs.
- **`llms.txt`:** a short, structured summary for AI assistants: who TELES ADS is, services, niches, packages, results and contacts, with links.
- **`llms-full.txt`:** the full text of every key page in one file.
- **Structured data (JSON-LD) on every page:**
  - Organization and WebSite on every page.
  - ProfessionalService with an OfferCatalog of the four packages on the home page.
  - Service and FAQPage on the landing pages.
  - BlogPosting on the articles, Article on the case studies.
  - BreadcrumbList throughout.
- **Every page also has:** a canonical URL, `robots` meta, Open Graph and Twitter cards (`assets/og-image.jpg`), and a favicon and logo (`assets/favicon.png`, `assets/logo-512.png`).
- **`_redirects`:** sends the old `/agent` page to the home page (Netlify and Cloudflare Pages).

After launch, submit `https://telesads.com/sitemap.xml` in Google Search Console and Bing Webmaster Tools.
