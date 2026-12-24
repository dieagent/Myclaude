# Ton'y Ai website: what is left, and how to build it

This file is for the agent that works on the Ton'y app. The website is finished except for the points below. They need facts, files or decisions that the website builder did not have.

## Before you start

- Never edit the finished `.html` files by hand. Change the files in `build/`, then run `python3 build/build.py`. It needs Python 3 and nothing else, and rewrites every page in every language in a few seconds.
- After each run, read the last lines. "texts without a translation" means a page still shows English in Hindi, Russian or Turkish. The list is in `build/i18n/missing.json`.
- Follow the rules in `TONY-AI-INFO.md`: no invented numbers, reviews or results, no promise of subscribers or profit, no "free", no "official Telegram partner", no names of the AI companies behind Ton'y. The name is always spelled "Ton'y".
- If a fact is missing, ask Leo. Do not guess.

| # | Task | Why it is not done | Needed before launch? |
|---|---|---|---|
| 1 | Terms of use page | You know the app rules | Yes |
| 2 | App privacy policy page | You know what the app stores | Yes |
| 3 | Website address and going online | No address was chosen yet | Yes |
| 4 | Launch wording | The app is not live yet | On launch day |
| 5 | Test the bot links | Needs the real bot | Yes |
| 6 | A person reads the texts and translations | Written by AI | Yes |
| 7 | Blog in Hindi, Russian and Turkish | Only the English blog was written | No |
| 8 | Monthly plan prices | Not public yet | No |
| 9 | Original logo files | Not received | No |
| 10 | Integrations page | Skipped on request | No |

---

## 1. Terms of use: `terms.html`

**How to build it**

1. In `build/build.py`, find the comment `# ---------- 404:`. Add this above it:

```python
legal_page("terms.html", "Terms of use", "December 24, 2026", "The rules for using Ton'y Ai in Telegram.", [
    ("h2", "1. Who we are"),
    ("p", "Ton'y Ai is made and owned by Teles Ads. " + content.HUMAN),
    ("h2", "2. What Ton'y does"),
    ("p", "One paragraph of text."),
    ("ul", ["First point", "Second point"]),
])
```

2. In `build/lib.py`, add it to `LEGAL`. This puts the link at the bottom of every page:

```python
LEGAL = [("Terms", "terms.html"), ("Privacy", "privacy.html"), ("Cookies", "cookies.html")]
```

3. Run the build. The heading, contents list and design are made for you. Then translate the new texts (see "How to add a translation").

**What to write.** These facts are already confirmed:

- Ton'y is an AI ads agent for Telegram Ads. It is made and owned by Teles Ads. It is in beta.
- A campaign launches only after the user approves the exact preview.
- Credits pay for the AI and are bought with Telegram Stars. TON is the ad budget. The two never mix.
- 1 TON deposited adds 1 TON to the ad budget and gives no credits.
- If Ton'y cannot answer, that message is not charged. An image is charged only when it is made.
- Telegram reviews every ad and can decline it. Its ad rules apply: https://ads.telegram.org/guidelines
- Ton'y does not promise subscribers, clicks or profit.

**What you must look up in the app, or ask Leo:**

- Legal name, address and country of the business, and which law applies
- Minimum age
- Refunds: unused credits, unused TON, a declined ad, a campaign stopped early
- Withdrawal of TON: is it possible, how long does it take, is there a fee
- Do credits expire
- What users may not advertise, and when an account can be blocked
- Who owns the ad texts and images that Ton'y makes
- Limits of responsibility, and how users hear about changes

A lawyer should read the final text, because the page is about money.

## 2. App privacy policy: `app-privacy.html`

`privacy.html` already exists, but it covers only the website. The app needs its own page.

Build it the same way: `legal_page("app-privacy.html", "Privacy in the Ton'y app", ...)`, then add `("App privacy", "app-privacy.html")` to `LEGAL`.

**Write one section for each of these, from the real app code:**

1. Who is responsible, and how to contact them (@Irugy, @Teiead)
2. What Telegram gives the app: user ID, name, username, language, photo
3. What the user gives: messages, voice messages, channel links, images
4. What the app reads from public channels
5. Payments: what is stored about Stars and TON deposits, including wallet addresses
6. Why each kind of data is needed
7. Who else receives data. Say "AI service providers" and "hosting providers". If the law requires their names, ask Leo first
8. How long each kind is kept. One fact is confirmed: ad images stay in My creatives for 30 days
9. How a user can see or delete their data
10. Security, in general words. Publish no technical details
11. Age limit, changes to the policy, date

After that, edit section 1 of `privacy.html` in `build/build.py`. It now tells people to message support about app data. Link to the new page there.

## 3. Put the website online

1. In `build/lib.py`, set `SITE = "https://your-address"`, with no slash at the end. Run the build. This adds canonical links, language links, share images, `sitemap.xml` and `robots.txt`.
2. Upload the folder. `build/`, `assets/source/`, `README.md`, `TODO-FOR-AGENT.md` and `tony-site-code.txt` do not need to go online.
3. With `SITE` set, addresses have no `.html`. The host must support that. On Vercel, `vercel.json` already does it.
4. Open the home page, one comparison page, one article and one page in each language on a phone.
5. Add `sitemap.xml` in Google Search Console.

If you ever add analytics or an ad pixel, the texts on `cookies.html` and `privacy.html` are no longer true. Change them first, and ask visitors for consent where the law requires it.

## 4. On launch day

1. In `build/lib.py`, set `LIVE = True`. The comparison pages change from "Get early access" to "Open Ton'y in Telegram", in all languages.
2. Search in `build/` for these words and update each text: `coming soon`, `launching soon`, `in beta`, `In beta`, `at launch`, `When Ton'y launches`, `planned`, `December`. Look in `build/blog/*.txt` too.
3. Changed English texts need a new translation. The build tells you which ones.

## 5. Test the bot links

The comparison pages open the bot with a tag, for example `https://t.me/TonyadAi?start=cmp_chatgpt` and `https://t.me/TonyadAi?start=cmp_hub`.

- Open one in Telegram. The bot must start normally with an unknown tag.
- To count visits from each page, save the tag in the bot. To see all of them, run `grep -rhoE "start=cmp_[a-z_]+" compare.html compare | sort -u`.

## 6. Let a person read it

- **Blog:** all 64 articles are written by AI. Read them before they go online, at least the ones about money and trading. If you cannot read all of them yet, publish them in groups. For this, move the unread `build/blog/*.txt` files to another folder, delete the `blog/` folder with the finished pages, and run the build. Then check that no article links to one that is not online yet.
- **Hindi, Russian, Turkish:** ask a native speaker to read the home page, pricing, one solution and one comparison page.
- **Solutions:** the example chats are invented examples, not customer stories. Keep the note that says so.
- **Comparisons:** facts and prices were checked on 24 December 2026. Check again every 3 months.

## 7. Blog in Hindi, Russian and Turkish

The 64 articles are English only. On the other languages, the Blog link opens the English blog.

1. In `build/lib.py`, set `BLOG_TRANSLATED = True`.
2. Run the build. `build/i18n/missing.json` now lists about 2,000 texts for each language.
3. Translate them, add them to the three files (see below), and build again until nothing is missing.

Do not leave the switch on with half of the texts translated. The pages would mix two languages.

## 8. Monthly plans

Lite, Pro and Pro Max are shown as "coming soon", without prices. When they open:

- Put the prices on the pricing page in `build/build.py`. Search for `Pro Max`.
- Update the question "How much are the monthly plans?".
- Update the guide "Credits and TON" in `build/content.py` and the budget articles in `build/blog/4-budget.txt`.

## 9. Logo files

The star logo on the website was redrawn to match the brand image. Leo has the originals: `tony.svg`, `tony-mono.svg`, `tony-512.png`, `tony-circle-640.png`. Compare them with `assets/logo/`. If they differ, replace the files and keep the same names. The logo inside the pages comes from `build/logo.svg` (star and name) and from the `star` icon in `build/lib.py`.

## 10. Integrations page

Skipped on request. The app facts name no integrations, so nothing may be claimed. If the app gets some, copy the features list: one hub page, plus one page for each integration that works today.

---

## Questions for Leo

1. **Languages of the app.** `TONY-AI-INFO.md` says English and Hindi. The comparison brief says people can chat in English, Hindi or Arabic. The website says English and Hindi. Which is right? The Russian and Turkish pages also say English and Hindi.
2. **TON or Gram.** Toncoin was renamed Gram (GRAM) in June 2026. The website says TON, like the app. One article, `ton-ad-budget-explained`, explains both names. Which name will the app show?
3. **Website address.** Which domain?

## How to add a translation

The files are `build/i18n/hi.txt`, `ru.txt` and `tr.txt`. Each text has two lines, then an empty line:

```
The English text, exactly as in missing.json
The translation
```

- Keep the marks `<b>`, `<a>`, `<br>` and `{i}` (an icon), in the same number and order.
- Do not use the straight quote `"` in a translation. Use “ ” or « ».
- Product names stay as they are: Ton'y, Teles V1, Stars, TON, Starter, Growth, Scale.
