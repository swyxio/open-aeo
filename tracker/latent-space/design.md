# Frontier AEO tracker — Style Reference

> A research paper with a neon spine: near-white pages, purple ink, and one loud orange-to-pink sunrise per page.

**Theme:** light, with a near-black header and one dark panel

Measured from [aeo.latent.space](https://aeo.latent.space) on 23 December 2026, at 1440, 1024 and 375 px wide. Where the live site is inconsistent (it has older teal styles under newer purple ones), this file records what a visitor sees. `look.css` in this folder implements it with the live site's own class names, so the two can be compared element by element.

The site reads as a working research tool, not a marketing page. Pages sit on warm paper white (`#fffdfb`), separated by thin lilac lines instead of shadows. Purple does the work: links, scores, the current tab, bars. The brand gradient (orange, blush, pink) appears once on a page, behind the title of a page that explains something. Data pages use a flat lilac band instead. Three typefaces have three jobs: system sans for reading, monospace for small labels, Georgia for ranks and scores.

## 1. Tokens — Colors

| Name | Value | Token | Role |
|---|---|---|---|
| Paper | `#fffdfb` | `--paper` | Page background |
| White | `#ffffff` | `--white` | Navigation, filter bar, cards, tables, inputs |
| Ink | `#25212b` | `--ink` | All body text and headings |
| Muted | `#635969` | `--muted` | Captions, secondary navigation, footnotes |
| Line | `#e5dfe9` | `--line` | Every border and divider |
| Wash | `#f6f0f9` | `--wash` | Table heads, prompt blocks |
| Band | `#f1e8f6` | `--band` | Title band on data pages |
| Purple | `#7334a4` | `--purple` | Scores, active tabs, group names, bars |
| Button purple | `#7436ab` | `--button` | Main button |
| Orchid | `#aa47c1` | `--orchid` | Underline of the current page, status dot |
| Header black | `#19171d` | `--header` | Header |
| Header lilac | `#edb9fa` | `--header-lilac` | "AEO tracker" and "BY LATENT SPACE" in the header |
| Night | `#211828` | `--night` | The tour panel |
| Night lilac | `#efbaff` | `--night-lilac` | Links and labels on the tour panel |
| Orange | `#ffa363` | `--orange` | Gradient start, tour position, bar start |
| Pink | `#e56eff` | `--pink` | Gradient end, bar end |
| Sunrise | `linear-gradient(115deg,#ffa363,#ffb0ac 55%,#e56eff)` | `--sunrise` | One title area per explaining page |
| Teal | `#087b85` | `--teal` | Second accent: the game, product profiles, comparison A |
| Deep teal | `#086d76` | `--teal-deep` | Filled buttons and bars on product profiles |
| Slate | `#6971ac` | `--slate` | Comparison B |
| Rail selected | `#dfedef` / `#075a66` | `--rail-on` | Selected category in the side list |
| Apricot | `#ffd4b4` | `--apricot` | First model of a pair |
| Mauve | `#e4bdf4` | `--mauve` | Second model of a pair |
| Search purple | `#30203b` | `--search` | Floating search button |
| Up | `#2e7d4f` | `--up` | Score rose since the last round (our addition) |
| Down | `#b3403a` | `--down` | Score fell since the last round (our addition) |

## 2. Tokens — Typography

### System sans — reading and headings · `--sans`
- **Substitute:** SF Pro on Apple devices, Segoe UI on Windows; no web font is loaded
- **Weights:** 400, 450, 550, 600, 650, 700, 750
- **Sizes:** 10 to 54 px
- **Line height:** 1.55 for text, 1.09 to 1.2 for headings
- **Letter spacing:** −1.2 px on page titles, −0.5 px on section titles, normal on text
- **Role:** everything a visitor reads. Titles are heavy (750) and tight

### System monospace — labels · `--mono`
- **Substitute:** SF Mono, Menlo
- **Weights:** 400, 600
- **Sizes:** 9 to 13 px
- **Letter spacing:** 1 to 1.8 px, uppercase
- **Role:** the small label above a title, table heads, "BY LATENT SPACE"

### Georgia — results · `--serif`
- **Weights:** 400, 600
- **Sizes:** 18 to 70 px
- **Role:** rank numbers, scores, big counts, and headings that state a result ("A first choice in 7 of 42 answers.")

### Type scale

| Role | Family | Weight | Size | Line height | Letter spacing | Token |
|---|---|---|---|---|---|---|
| Home title | sans | 750 | clamp(32px, 3.8vw, 54px) | 1.09 | −1.2px | `--t-hero` |
| Page title | sans | 750 | 36px | 1.15 | −1.2px | `--t-title` |
| Compare title | sans | 750 | 48px | 1.1 | −1.5px | — |
| Report heading | sans | 750 | clamp(26px, 2.6vw, 34px) | 1.2 | −0.9px | `--t-report` |
| Group heading | sans | 700 | 23px | 1.3 | −0.5px | — |
| Report text | sans | 400 | 17px | 1.55 | 0 | — |
| Body | sans | 400 | 14px | 1.55 | 0 | `--t-body` |
| Navigation | sans | 400 / 650 | 12px | 1.55 | 0 | — |
| Label | mono | 600 | 13px | 1.4 | 1px | `--t-label` |
| Table head | mono | 400 | 9px | 1.6 | 0.4px | — |
| Score | serif | 400 | 24px | 1.2 | 0 | `--t-score` |
| Big count | serif | 400 | 42px | 1.2 | −0.045em | — |

## 3. Tokens — Spacing & Shapes

**Base unit:** 4px · **Density:** compact on data pages, roomy on Home and Methodology

### Spacing scale

| Name | Value | Token |
|---|---|---|
| xs | 4px | `--s1` |
| sm | 8px | `--s2` |
| md | 12px | `--s3` |
| base | 16px | `--s4` |
| lg | 24px | `--s6` |
| page | 28px | `--gutter` |
| xl | 32px | `--s8` |

### Border radius

| Element | Value |
|---|---|
| Title bands, gradient areas, finding cards | 0 |
| Product icon | 4px |
| Buttons, inputs, profile panels | 5px |
| Table, card | 7px, 8px |
| Search button, game board, compare scope | 10px |
| Compare summary | 12px |
| Deep-dive cards | 14px |
| Tour panel, search dialog | 16px |

### Layout
- **Max width:** data pages fill the window; Home 1320px, Compare 1200px, Play 1060px
- **Section gap:** 24 to 48px
- **Card padding:** 14 to 28px
- **Element gap:** 8 to 16px

## 4. Components

### Header
**Role:** says what this is and which round is on screen

Black bar, 78px high on Home and Play and 72px elsewhere, 14px 28px padding. A 40px hexagon logo, then "Frontier" in white 18px/700 and "AEO tracker" in `#edb9fa` at weight 450, then "BY LATENT SPACE" in 12px mono behind a 1px `#63586a` line. The research round sits at the right in 11px `#ddd5e3`: "V6 research snapshot · December 2026" on Home and Play, "● V6 across situations · December 2026" with a 7px orchid dot elsewhere. On phones only the logo and two stacked lines of name remain.

### Navigation
**Role:** nine pages in one row

White bar, 12px links 25px apart with 11px vertical padding. The current page is weight 650 with a 3px orchid underline. Methodology and Debug are 11px and muted. Under 700px it becomes a "Go to" select.

### Search button and dialog
**Role:** jump to any product, category or page

A button fixed 18px from the bottom right, `#30203b`, 10px radius, shadow `0 4px 20px #24132f33`, "Search" with a lilac ⌘ K. The dialog is 880px wide with 16px radius over a blurred `#21182a88` backdrop: a lilac top with "Find your way around", a full-width input, then two scrolling columns ("Research & tools", "Products & categories"). The selected row is `#ead7f4`. Arrow keys move, left and right switch columns, Enter opens, Escape closes.

### Main button
**Role:** the one next step on Home

`#7436ab`, white 14px/650, 15px 22px padding, 5px radius. Darkens on hover.

### Quiet button
**Role:** everything else that is pressed

White, 1px `#e5dfe9` border, 5px radius, 8px 13px padding, 12px text. Lilac wash on hover.

### Sunrise title
**Role:** opens Home, Play, Methodology and Sources

The gradient, square corners, 28px padding. Text on it is dark (`#291e2e`, `#392a40`), never white. On Home the second line of the title is weight 400 in `#752894`.

### Tour panel
**Role:** shows real results within five seconds of arriving

Night purple, 16px radius, 26px padding, with two soft glows (purple top left, orange bottom right). A 30-segment map of 6px bars, a 27 to 38px question, three ranked products with 8px orange-to-pink bars and one-decimal scores, coverage, and a link to the category. See Motion.

### Title band
**Role:** opens data pages

Flat `#f1e8f6`, square, 22px 24px padding. A small mono label, a 36px title, and at the right the coverage ("42 / 42", 22px/550 purple, over "usable answers").

### Filter bar
**Role:** narrows rankings by model and question wording

White strip under the navigation, 14px 28px padding. 10px uppercase labels over 34px controls. Models opens a checklist with an "Only" shortcut on each row.

### Category list (side rail)
**Role:** all categories, always one click away

185 to 208px wide, `#fbfcfd`, sticky, scrolls on its own. A search field, "All categories" with a count, then groups under 10px/600 purple uppercase names. The selected row is `#dfedef` with `#075a66` text. Hidden under 900px.

### Ranking card
**Role:** a category's top three

White, 8px radius, 14px padding, four across at 1440px. Each 39px row has a Georgia rank in `#839787`, a 24px icon, the name, and a score. **Our changes:** no ↗ arrows, and the change since September 2026 beside each score, one decimal, green or red. A purple line shows how many answers were usable, then "42/42 validated · net AEO score" and a link.

### Product icon
**Role:** recognition at a glance

24px, 4px radius, `object-fit: contain` on white. With no icon: the first letter, weight 600, `#344853` on `#e8edef`.

### Leaderboard table
**Role:** the full ranking for one question

White, 7px radius, 1px line. 9px mono heads on `#f6f0f9`. Rows are 72px: Georgia rank, icon and name, a 24px Georgia purple score, first-choice share over "33 of 42 answers", and a "View queries" button.

### Tabs
**Role:** views of one category

12px text, 18px apart, on a 1px line. The current tab is purple with a 2px underline.

### Answer drawer
**Role:** the evidence behind any number

A panel fixed to the right, 600px wide and full height, Georgia 24px title, sticky top with "Close ×". Each answer is a white card with the exact prompt on `#f8f8f3`, the products it discusses with small role tags, and the original answer.

### Finding cards
**Role:** the study's headlines

Two by two, square, 24px padding. The first row is filled (lilac `#f7ecff` left, cream `#f8f3ec` right); the second row has no fill. A mono label, a 24px statement, 17px text, then the evidence: chips, a pair of model tiles with six dots each, or thin bars in `#bd5819`.

### Deep-dive cards
**Role:** invite a longer read

Two side by side, 14px radius, 28px padding, cream `#f5e9dc` and dark plum `#392047`. The bottom line underlines on hover.

### Comparison bar
**Role:** splits answers into A only, B only, both, neither

12px high, four parts: teal `#087b85`, slate `#6971ac`, `#acbec7`, `#e0e5e8`. The same four colors mark the key and the four result tiles.

### Model grid
**Role:** which model recommended a product, in which wording

A 7 by 6 grid of 28px cells with 4px gaps: first choice dark teal with a white P, alternative `#d5eceb`, conditional `#e7e2f0`, absent `#f5f6f6`. Each cell opens its answer.

### Game board
**Role:** guess the top three, then see the real ranking

A white bank of product tiles beside a dark `#173643` board. Rank numbers are Georgia in `#eedba8`. The reveal button is teal and faded until every slot is filled.

## 5. Motion

| What | How |
|---|---|
| Tour slide | Opacity .55s ease; transform .75s `cubic-bezier(.2,.7,.2,1)`, arriving from 35px to the side at 108% size |
| Tour bars | Grow from the left over .85s, same curve, second and third bars .1s and .2s later |
| Tour position | The current segment turns orange and stretches to 1.8 times its height over .3s |
| Tour timing | A new category every 2 seconds. Waits 8 seconds after any touch; stops while hovered, focused, off screen, in a hidden tab, or with help open |
| Tour drag | The slide follows the pointer up to 180px and tilts up to 7°; past 55px it turns the page |
| Game reveal | Rows rise 8px and fade in over .35s, 75ms apart |
| Cards and buttons | Color and shadow changes at .15s |

With "reduce motion" on, the tour does not advance by itself and nothing slides.

## 6. Do's and Don'ts

**Do**
- Put a number's evidence one click away. Every score, cell and dot opens the answers behind it
- State results as plain sentences ("E2B leads on first-choice frequency.")
- Show coverage beside every score: "42/42 validated"
- Keep the gradient for one title per page
- Use Georgia only for ranks, scores and statements of a result

**Don't**
- Don't use white text on the gradient
- Don't round title bands or finding cards
- Don't add shadows to cards; only floating things (search, menus, dialogs) have them
- Don't color a score red for being low. Red and green mean change since the last round
- Don't put ↗ after product names

## 7. Surfaces

| Level | Name | Value | Purpose |
|---|---|---|---|
| 0 | Paper | `#fffdfb` | Page |
| 1 | White | `#ffffff` | Navigation, cards, tables |
| 1 | Rail | `#fbfcfd` | Category list |
| 2 | Wash, band | `#f6f0f9`, `#f1e8f6` | Heads and title bands |
| 3 | Night | `#211828` | Tour |
| 4 | Header black | `#19171d` | Header |

## 8. Elevation

Flat by default, with 1px lines doing the separating. Four things float: the search button (`0 4px 20px #24132f33`), help cards (`0 8px 32px #29183425`), search results (`0 10px 30px #20334425`) and the answer drawer (backdrop only).

## 9. Imagery

No photos or illustrations. The only pictures are the hexagon logo and each product's own small icon, which bring in all other color. Arrows and marks are text characters (→ ↓ ⓘ ⠿ ×), not an icon set.

## 10. Agent Prompt Guide

**Quick colors:** text `#25212b` · page `#fffdfb` · line `#e5dfe9` · action `#7436ab` · score `#7334a4` · band `#f1e8f6` · gradient `#ffa363 → #ffb0ac → #e56eff`

1. Build a category page: lilac band with a mono group label, a 36px/750 title and "42 / 42 usable answers" at the right; four 12px tabs; a white table with 9px mono heads, 72px rows, Georgia ranks and 24px Georgia purple scores.
2. Build a tour panel: `#211828`, 16px radius, two radial glows, a segmented map, one question at 750 weight, three ranked rows with orange-to-pink bars that grow from the left.
3. Build a finding: square `#f7ecff` card, 24px padding, mono label in purple, a 24px sentence that states the result, 17px explanation, then thin `#bd5819` bars.

## 11. Layout

Header, navigation and (on rankings) a filter bar run the full width. Rankings are a side list plus content. Home is a 1.45 to 1 split (gradient left, tour right), then full-width sections alternating two columns with single tables. Models has its own 210px list. Compare is a single centered column. Breakpoints: 1200 (four cards to three), 1050, 900 (side list hides), 700 (navigation becomes a select, everything becomes one column).

## 12. Similar Brands

- **Our World in Data:** claims with their data one click away
- **Stripe's older docs:** compact sans with small monospace labels
- **FiveThirtyEight:** heavy sentence headlines over plain tables

## 13. Quick Start

```css
:root {
  --paper: #fffdfb; --white: #fff; --ink: #25212b; --muted: #635969; --line: #e5dfe9;
  --wash: #f6f0f9; --band: #f1e8f6; --purple: #7334a4; --button: #7436ab; --orchid: #aa47c1;
  --header: #19171d; --header-lilac: #edb9fa; --night: #211828; --night-lilac: #efbaff;
  --orange: #ffa363; --pink: #e56eff; --sunrise: linear-gradient(115deg, #ffa363, #ffb0ac 55%, #e56eff);
  --teal: #087b85; --teal-deep: #086d76; --slate: #6971ac;
  --sans: system-ui, -apple-system, sans-serif; --mono: ui-monospace, Menlo, monospace; --serif: Georgia, serif;
}
```

```css
@theme {
  --color-paper: #fffdfb; --color-ink: #25212b; --color-line: #e5dfe9; --color-band: #f1e8f6;
  --color-purple: #7334a4; --color-orchid: #aa47c1; --color-orange: #ffa363; --color-pink: #e56eff;
  --font-sans: system-ui, sans-serif; --font-mono: ui-monospace, monospace; --font-serif: Georgia, serif;
}
```
