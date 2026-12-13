# Visual Docs And Due Diligence Files

For founders and researchers who want research that reads like an investor's file, not a dashboard.

Your agent turns research into one self-contained HTML page: dark, minimal, with icons on everything, KPI tiles, tabs, line charts, bars, funnel diagrams and thin tables, set in Geist. Every number carries a label (VERIFIED, CLAIMED, ESTIMATED or INFERENCE) and a linked source. Use it for due diligence on a company or product, competitor breakdowns, comparisons and step-by-step explainers.

## Install

```bash
npx skills add rossark0/skills --skill rossark-visual-doc
```

`npx skills add rossark0/skills` installs all of my skills.

It needs Python 3 and npm, which fetches the Geist font on the first build. The check step needs Playwright:

```bash
pip install playwright && playwright install chromium
```

## Why use it?

Research pages made by agents look like a SaaS dashboard: gradients, big bright numbers, revenue figures with no source and guesses written as facts.

This skill makes a quiet page you can trust:

- **A label on every number.** VERIFIED when the proof is visible, CLAIMED when someone said it, ESTIMATED with the math shown inline, INFERENCE for a reading of the evidence. In charts, ink marks are verified and gray marks are claims.
- **Sources at the source.** Revenue checked where it can be (TrustMRR, founder posts with a Stripe screenshot), traffic from Similarweb, reviews from G2 and Trustpilot. When two sources disagree, it shows both. When a number isn't public, it says so and lists it under Gaps.
- **Public sources only.** No sign-ups, purchases or contacting anyone without asking.
- **One calm look.** Always dark, one 760px column, hierarchy from weight and color, no shadows, gradients or emoji. Original stroke icons only, never brand logos.
- **Charts from code.** Line charts, bars (with a square-root scale so small companies stay visible), price-range bars and funnels come from small generators, not hand-drawn SVG.
- **Checked before you see it.** Screenshots at desktop and phone widths, every tab and every chart, plus a check for anything that runs off the screen.

## How it works

1. **Write.** The page body with placeholders, and a small parts file that fills them with charts.
2. **Build.** `python3 scripts/vx.py build body.html page.html "Page title" parts.py` embeds the font, styles, icons and tabs into one file.
3. **Check.** `python3 scripts/shot.py page.html shots`, then a look at every image for overlapping labels and text that doesn't fit.
4. **Fix at the source.** Changes go into the body or parts file and the page is rebuilt, never patched by hand.

## Try it

- "do a due diligence on this company: who owns it, how much it makes, how it sells"
- "break down my top 5 competitors in one page"
- "compare the pricing of these three tools"
- "explain how this funnel works, step by step"

## Reference

- **[SKILL.md](./SKILL.md)**: The skill. When to use it, design rules, evidence labels, the due diligence structure, components, and research and writing rules.
- **[assets/style.css](./assets/style.css)**: The stylesheet: dark palette and every component.
- **[assets/icons.svg](./assets/icons.svg)**: The icon sprite. Original stroke icons on a 24px grid.
- **[assets/tabs.js](./assets/tabs.js)**: Grouped tabs, each group switching on its own.
- **[scripts/vx.py](./scripts/vx.py)**: The build command, plus the line chart, bars, range bars and funnel generators.
- **[scripts/shot.py](./scripts/shot.py)**: Screenshots at 1100 and 390 px, every tab and chart, and the overflow check.
- **[examples/due-diligence.body.html](./examples/due-diligence.body.html)** and **[due-diligence.parts.py](./examples/due-diligence.parts.py)**: A complete, approved page on Postiz, Fastlane and their competitors, to copy patterns from.
