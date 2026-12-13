![Skills](assets/cover.png)

# Skills

Skills for your AI agent: growth, motion and design.

More on [rossark0.com](https://rossark0.com).

## Install

```sh
npx skills add rossark0/skills
```

That installs all of them. To add just one, name it:

```sh
npx skills add rossark0/skills --skill rossark-offer-design
```

From a local checkout, run `npx skills add .` in the repo root. Each skill's folder has a README with what it does, what it needs and prompts to try.

## Skills

- [rossark-motion-skill](skills/rossark-motion-skill/SKILL.md): Bring anything drawn to life with calm, believable 60 fps motion, in React Native and SwiftUI. Own repo: [rossark0/rossark-motion-skill](https://github.com/rossark0/rossark-motion-skill).
- [rossark-particles-drawing](skills/rossark-particles-drawing): Draw anything in white dots, even an SVG the agent writes line by line while it talks, with motion where no dot ever jumps. Own repo: [rossark0/rossark-particles-drawing](https://github.com/rossark0/rossark-particles-drawing).
- [rossark-duolingo-character-style](skills/rossark-duolingo-character-style): Draw people and characters in Duolingo's flat illustration style, with rules measured from its brand guide. Own repo: [rossark0/rossark-duolingo-character-style](https://github.com/rossark0/rossark-duolingo-character-style).
- [rossark-visual-doc](skills/rossark-visual-doc): Dark, icon-rich one-page visual docs and due diligence files, with VERIFIED / CLAIMED / ESTIMATED labels on every number. Makes KPI tiles, tabs, line charts, funnel diagrams, price-range bars and evidence labels. Installs with the rest; to build and check a page, run these from the skill folder (needs npm for the Geist font and `pip install playwright && playwright install chromium` for the check):

  ```sh
  python3 scripts/vx.py build body.html page.html "Page title" parts.py
  python3 scripts/shot.py page.html shots
  ```
- [rossark-viral-slideshows](skills/rossark-viral-slideshows): Make TikTok and Instagram photo carousels that promote your app, in formats copied from posts that went viral. Give it your App Store link and it pulls your icon, store card and screenshots, finds images on Pinterest, writes the slides and renders them with a swipeable preview. Comes with 3 formats read from real viral posts (chat DMs with reaction faces, question cards, ranked cards), and builds a new one from any post you bring. The first run sets up a Python environment with `bash scripts/setup.sh` (needs Python 3 and Google Chrome).
- [rossark-viral-scout](skills/rossark-viral-scout): Find TikTok accounts that promote one app and are going viral right now. It checks each one against strict rules (active, viral, not a fluke, not boosted, one real app), names the video format it uses, and files it in an Obsidian vault with covers, format notes and niche indexes. Reads pages only in the built-in browser, with sound off; an optional Apify path screens long lead lists faster (needs your own Apify token).
- [rossark-business-diagnosis](skills/rossark-business-diagnosis): Interview a founder, keep a living Business Sheet, find the bottleneck and the next step.
- [rossark-market-research](skills/rossark-market-research): Research a market and its customers: proof of demand, real customer phrases and competitors.
- [rossark-offer-design](skills/rossark-offer-design): Design offers and prices, with bonuses, guarantees, an offer ladder and US pricing rules.
- [rossark-conversion-copy](skills/rossark-conversion-copy): Write, grade and rewrite conversion copy for ads, sales pages, VSLs, email and checkout.
- [rossark-aso-global](skills/rossark-aso-global): Find App Store and Google Play keywords and write store metadata, one market at a time.

## License

[MIT](LICENSE)
