---
name: rossark-minimal-visual-explainer
description: Build a quiet, minimal one-page visual explainer (flows, bars, tabs, numbered steps, thin tables) in Geist with a 3-color palette. Use for research breakdowns, comparisons, playbooks and how-tos people will skim and share.
---

# Minimal visual explainer

One self-contained HTML page that explains something visually without looking like a dashboard. Hierarchy comes from weight and color, not size. Every number has a source.

## When to use

- Research or competitor breakdowns ("how X, Y, Z do it")
- Step-by-step playbooks and how-tos
- Comparisons with a few numbers worth seeing at a glance

Not for: dense dashboards, slide decks, long documents.

## Design rules

- **Font:** Geist, two weights only (400 and 500), embedded as base64 woff2 from the npm `geist` package. Same size for titles and body (15px); hierarchy is weight + color.
- **Colors:** background `#FDFDFC`, ink (titles, names, numbers) `#21201C`, body text `#63635E`. Light gray fills only for surfaces: `#F4F4F2`, `#ECECE9`, lines `#E9E9E6`. No accent color.
- **Layout:** one column, max 760px, generous space between sections (72px). Mobile: flows stack vertically, tables scroll sideways.
- **No** shadows, gradients, icons or emoji decoration. Rounded gray surfaces (12px) and pills (99px) only.

## Components (all in `assets/template.html`)

| Component | Use it for |
|---|---|
| Header: title, gray subtitle, one dark takeaway line | The page's single conclusion up top |
| `fact` / `inference` tags | Label every claim: seen in the source vs your read |
| `.flow` steps with arrows | A process or funnel, 3–4 steps |
| `.bars` | One metric compared across 2–8 items |
| `.tabs` + `.panel` | One section per subject without a wall of text |
| `.ex` example cards | A real example with its number in dark |
| `.steps` numbered list + `.post` cards | Step-by-step how-to with copyable lines |
| thin `table` | Side-by-side comparison |
| `.foot` sources | Every source linked, plus when numbers were read |

## Writing rules

- Short. A step is a bold one-line instruction plus at most one hint line or example card.
- Lead with the conclusion; details go in tabs.
- Every number traceable to a source in the footer. Self-reported numbers say so.
- Separate facts from inference with the tags. Never present a guess as a fact.

## Build

1. Copy `assets/template.html` to `page.src.html` and replace the placeholder content. Keep the `@font-face` placeholders `__GEIST_400__` and `__GEIST_500__`.
2. Run `python3 scripts/build.py page.src.html page.html`. It embeds the fonts and saves desktop and mobile screenshots.
3. Look at both screenshots before sharing. Fix overflowing labels, cramped tables and any step longer than two lines.
4. Publish the single `page.html` file wherever you host pages.
