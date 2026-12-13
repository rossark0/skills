# Global ASO For Your App

For app founders who want to be found on the App Store and Google Play in more countries.

Your agent runs your App Store Optimization one market at a time. It reads your repo to learn what the app really does, maps the needs that lead people to an app like yours, writes 40 to 70 keywords the way people search in that market's language, and builds two versions of your store page (name, subtitle, keywords field, descriptions) checked against each store's limits. A few weeks after release it compares the results with where you started. Everything is saved in `docs/appstore/aso/` in your repo, with a status file, so the next session picks up where you stopped.

## Install

```bash
npx skills add rossark0/skills --skill rossark-aso-global
```

`npx skills add rossark0/skills` installs all of my skills.

It needs Python 3 for the length check. Without it, the agent tells you and only goes on with your OK. Search popularity and difficulty come from the ASO tool you already use: the skill has no store search data of its own, and asks you to bring the numbers.

## Why use it?

Agents doing ASO make up search volumes, translate keywords word for word, count characters wrong and slip competitor names into the keywords field.

This skill works the other way:

- **No invented numbers.** Popularity, difficulty, ranking and downloads only come from you or from files you saved.
- **Localized, not translated.** Keywords are written the way someone in that market would type them, including English words used there, with their meaning in your language beside each one.
- **Only what your app does.** It reads your README, screens, translation files and onboarding text, and drops any term the app doesn't serve.
- **Counted by a script.** `check_metadata.py` checks every field limit (the App Store keywords field is 100 bytes, so fewer accented or non-Latin letters fit), words repeated across name, subtitle and keywords, and words repeated across other localizations that count in search in the same countries.
- **Stops where judgment matters.** You review the needs map, validate the keywords in your tool, have a native speaker check the doubtful ones and pick the final version. It never moves two steps at once.
- **Leaves your app alone.** It only writes inside `docs/appstore/aso/`, and shows you the diff before touching any metadata files in your repo.

## How it works

1. **Prepare.** It learns the app, asks which stores and countries matter, and saves where you start from.
2. **Needs map.** 15 to 25 needs your app serves, each tied to a real feature, for you to review.
3. **Keywords.** 40 to 70 candidates per market, with a plain list to paste into your ASO tool.
4. **Metadata.** Two versions with different strategies, checked by the script. You pick one.
5. **Measure.** A few weeks after release: ranking, search impressions and downloads against where you started, then the next market.

## Try it

- "keywords for launching in Japan"
- "rewrite my App Store subtitle for Brazil"
- "which countries should I start with?"
- "here's the CSV from my ASO tool for Mexico, pick the keywords"
- "the Germany update went live three weeks ago, here are the numbers"

## Reference

- **[SKILL.md](./SKILL.md)**: The skill. The rules, the five steps and where it stops to wait for you.
- **[store-reference.md](./store-reference.md)**: Field limits and search weight on both stores, how the App Store combines fields, which languages count in each country, and how to pick terms.
- **[templates.md](./templates.md)**: The layout of `docs/appstore/aso/` and the format of every file in it.
- **[scripts/check_metadata.py](./scripts/check_metadata.py)**: Checks field lengths and repeated words in a version, and across other localizations.
