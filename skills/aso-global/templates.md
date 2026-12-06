# Templates for the files in `docs/appstore/aso/`

Use these formats so any future session understands what has already been done.

## Structure

```
docs/appstore/aso/
├── status.md
├── baseline.md
├── needs-map.md
└── markets/
    └── <code>/                    for example en-GB, es-MX, pt-BR
        ├── candidates.md
        ├── tool-list.txt
        ├── validation.csv         data brought by the user (or validation.md)
        ├── version-1.json
        ├── version-2.json
        ├── metadata.json          final version
        ├── metadata.md            final version with notes
        └── results.md
```

## status.md

```markdown
# ASO status

Updated on: YYYY-MM-DD
Stores: App Store, Google Play
ASO tool: ...

## Markets

| Code | Countries it serves | Other localizations that count on the App Store | Last step done | Next step |
|---|---|---|---|---|
| en-GB | international audience searching in English | none | 2 (candidates) | user validates in the tool |

## Decisions

- YYYY-MM-DD: ...

## Releases

| Code | Store | Date | App version | Measure from |
|---|---|---|---|---|
```

## baseline.md

Log:

- the date the data was collected;
- the current metadata, by localization and store;
- if the user has them, the current rankings for the relevant keywords;
- if the user has them, the downloads by country.

## needs-map.md

The approved understanding, followed by the table from Step 1.

## candidates.md

Log:

- the table from Step 2;
- the 10 most promising terms, with reasoning;
- the low-confidence terms;
- the skipped needs.

## version-N.json and metadata.json

```json
{
  "market": "en-GB",
  "app_store": {
    "name": "",
    "subtitle": "",
    "keywords": "",
    "promotional_text": ""
  },
  "google_play": {
    "title": "",
    "short_description": "",
    "full_description": ""
  }
}
```

Leave out the store the app is not on. `promotional_text` and `app_store.description` are optional.

## metadata.md

For each field, log:

- the final text;
- the count shown by the script;
- in one line, why those terms were chosen.

At the end, note the date and which version was chosen.

## results.md

```markdown
| Term | Ranking before | Ranking after | Note |
|---|---|---|---|
```

Below the table, log the impressions from search and the downloads in the market's countries, before and after, with the dates of the measurements.
