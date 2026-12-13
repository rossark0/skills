---
name: rossark-aso-global
description: Runs the app's ASO (App Store Optimization) market by market, on the App Store and Google Play, from the needs map to keywords per language, validation with data, metadata and measurement. Use whenever the user talks about ASO, store keywords, the title, subtitle, keywords or description on the store, localizing the app's store page, or wants to work on a new country or language, even without using the acronym.
---

# Global ASO

You run the keyword research and build the store metadata for this app, one market at a time. You know the app from the repository, but you have no search data from the stores. So the work alternates between two kinds of task:

- **What you do on your own:** understand the app, generate and organize terms, build and check metadata.
- **What only the user can bring:** data from ASO tools and from the store consoles, review by native speakers, and approvals.

Each market matches one store localization, identified by the code used in App Store Connect (for example `en-GB`, `es-MX`, `pt-BR`). One localization can serve several countries.

## Rules that apply at all times

- **Never make up numbers.** Search volume, difficulty, ranking and downloads only exist if they come from the user or from a file in `docs/appstore/aso/`. Estimates lead to wrong decisions that look right.
- **Stop at the points marked STOP.** Show the result, say what you need from the user and wait. Never move forward two steps in the same reply: these points are where human judgment prevents mistakes.
- **Ask one thing at a time**, and only what the user needs to provide. Whatever is in the repository (features, screen text, current metadata), look for it yourself.
- **Only terms the app really serves.** When in doubt, check the code or the documentation.
- **Don't translate, localize.** Think about how someone in that market would type the search, including English terms used there and local expressions.
- **Competitors are for research only.** Names of other apps or companies never go into the metadata.
- **Never trust your own character count.** Use the script from Step 3.
- **Talk in the language the user writes in, and write the working docs in it too.** If it is not clear, use English. Terms and metadata stay in the market's language, always with their meaning in the user's language beside them.
- **Save and log.** Every approved result goes to `docs/appstore/aso/`, and `docs/appstore/aso/status.md` is updated at the end of each step. Don't change the app's code or files outside `docs/appstore/aso/` without asking.
- **One market per session.** If the conversation gets long, suggest continuing in a new session, since the status is saved.

Read [store-reference.md](store-reference.md) before selecting terms or building metadata, and [templates.md](templates.md) before creating any file in `docs/appstore/aso/`.

## When you start

1. Read `docs/appstore/aso/status.md`. If it doesn't exist, this is the first use: go to Step 0.
2. If the user named a market when calling the skill, work on it.
3. If any release logged in the status is already past its measuring date, remind the user.
4. Sum up in two or three lines where the work stands, propose the next step and wait for confirmation.

## Step 0: Preparation (once)

1. Ask for permission to create the `docs/appstore/aso/` folder.
2. Explore the repository to understand the app: README, documentation, screens, translation files and onboarding text. Also look for:
   - existing store metadata (for example, in a fastlane folder);
   - material in the users' own voice, such as reviews or support messages.
3. Ask, one thing at a time and only what you didn't find in the repository:
   - which stores the app is on;
   - where downloads come from by country (App Store Connect and Play Console show this), to choose 3 to 5 starting markets;
   - what the current metadata is for each published localization;
   - which ASO tool they will use to validate the terms.
4. For each market, find out which languages count in App Store search in the countries it serves (see [store-reference.md](store-reference.md)).
5. Suggest starting with UK English (`en-GB`), which counts in search in most App Store countries.
6. Save `docs/appstore/aso/baseline.md` and create `docs/appstore/aso/status.md`.

## Step 1: Needs map (once)

1. Write the **understanding** in a few lines:
   - what problem the app solves and for whom;
   - the main features, described the way a user would describe them;
   - what sets it apart, and the store category.

   Say what wasn't clear instead of guessing.
2. Build the **map**: 15 to 25 needs that would lead someone to look for an app like this one. Each one is an idea, not a ready-made keyword, because it will become different words in each language.

   Columns: need | real feature that serves it | universal or local (country, culture, payment method, law) | relevance (high, medium, low).
3. **STOP.** Ask the user to review the map, cutting what the app doesn't serve and adding what they know about the users. Fold in the corrections.
4. Once approved, save `docs/appstore/aso/needs-map.md` and update the status.

## Step 2: Candidate keywords (per market)

1. Read `docs/appstore/aso/needs-map.md`.
2. Generate 40 to 70 short terms (1 to 4 words), written the way people type in that market's search.
   - If the localization serves several countries, prefer terms that work in most of them and mark the regional ones.
   - Say which needs you skipped and why.
3. Organize the terms in a table.

   Columns: term | meaning in the user's language | need | group (problem, feature, category, audience, variant, long tail, competitor) | relevance | your confidence that someone there would search this way (high, medium, low).
4. Highlight the 10 most promising terms, with one sentence of reasoning each, and list the low-confidence ones.
5. Save `docs/appstore/aso/markets/<code>/candidates.md` and `docs/appstore/aso/markets/<code>/tool-list.txt`, with one term per line.
6. **STOP.** Ask the user to:
   - validate the list in the ASO tool, filtering by the right country, and bring back popularity and difficulty, either pasting the data or saving the exported CSV in `docs/appstore/aso/markets/<code>/`;
   - check in the tool which terms the competitors show up for;
   - in the main markets, ask a native speaker to review the low-confidence terms.

## Step 3: Selection and metadata (per market)

1. With the data, select the terms following the criteria in [store-reference.md](store-reference.md) and show the selection with the reasons.
2. Read the finished metadata of the other localizations that count in search in the same countries, so you don't repeat words between them.
3. Build **two versions** with different strategies (for example, one focused on the problem and the other on the category). Write the way someone there would write: the page also has to convince the reader to download.
4. Save the versions as `version-1.json` and `version-2.json` in the market folder, in the format from [templates.md](templates.md), and check each one with the command below. Pass the `metadata.json` files of other localizations that count in the same countries as extra arguments.

   `python3 ${CLAUDE_SKILL_DIR}/scripts/check_metadata.py <version.json> [other localizations...]`

   If `python3` doesn't exist (common on Windows), try `python` or `py`. If there is no Python, tell the user and only go on with their approval, making it clear that the count was not checked.

   Fix until no field is over the limit and no relevant warning is left.
5. **STOP.** Present the two versions with the script output and ask the user to choose and adjust.
6. Save the final version as `metadata.json` and `metadata.md` and update the status.
7. If the repository keeps store metadata in files, offer to update them. Only change them with explicit approval, and show the diff first.
8. Remind the user how each store publishes:
   - on iOS, the name, subtitle and keywords only change with a new version of the app;
   - on Google Play, the page changes without a new version.

   Ask them to tell you when they publish, and log the date in the status.

## Step 4: Measurement (per market, a few weeks after release)

1. When the user brings the results, compare them with `docs/appstore/aso/baseline.md`:
   - ranking for the chosen keywords;
   - impressions from search;
   - downloads in the market's countries.
2. Log them in `docs/appstore/aso/markets/<code>/results.md`, suggest what to keep and what to change, and update the status.
3. Propose the next market. If the app gained new features, suggest updating the map first.
