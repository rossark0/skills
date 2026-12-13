# Store reference

Limits and rules checked in 2026. If App Store Connect or Play Console shows something different, what the store shows wins.

## Limits and search weight

| Field | JSON key | Limit | Counts for search? |
|---|---|---|---|
| App Store: name | `app_store.name` | 30 characters | Yes, with the most weight |
| App Store: subtitle | `app_store.subtitle` | 30 characters | Yes |
| App Store: keywords | `app_store.keywords` | 100 bytes | Yes (hidden field) |
| App Store: promotional text | `app_store.promotional_text` | 170 characters | No |
| App Store: description | `app_store.description` | 4,000 characters | No |
| Google Play: title | `google_play.title` | 30 characters | Yes |
| Google Play: short description | `google_play.short_description` | 80 characters | Yes |
| Google Play: full description | `google_play.full_description` | 4,000 characters | Yes |

## App Store

### Keywords field

- Separate the words with commas, with no space after the comma.
- Apple describes the limit in bytes. Accented letters and non-Latin alphabets take more than one byte per character, so fewer characters fit in those languages.
- Apple asks for keywords longer than two characters.
- The app name and the company name already count in search and don't need to go in this field.
- Names of other apps or companies are not allowed.

### How search combines the fields

- Search combines the words from the name, the subtitle and the keywords field. Don't repeat words between these fields.
- In the keywords field, prefer single words to phrases, to multiply the combinations.

### Languages that count in each country

- Each country uses one default language in search and, in most cases, one or more additional ones.
- Don't repeat words between localizations that count in the same country. ASO guides say word combinations form within each localization, not across them.
- To find out which languages count in each country, use the official table: https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations
- If you have web access, check the table; if not, ask the user to check it.
- Patterns seen in the table in 2026:
  - UK English is the default or an additional language in most countries;
  - Mexican Spanish is the default in almost all of Spanish-speaking Latin America.

### Publishing

- The name, subtitle and keywords only change together with a new version of the app.
- The promotional text can change at any time.
- The description doesn't count for App Store search: write it to convince, not to rank.

## Google Play

- The title, short description and full description count for search.
- Use the main terms naturally in the full description. Google Play doesn't allow excessive keyword repetition.
- The store page can be changed without releasing a new version of the app.
- Names of other apps also stay out of the metadata.

## Selection criteria

- First, high relevance with reasonable demand.
- If the app is little known in the market, specific and less contested terms come before generic ones, which tend to be dominated by big apps.
- The strongest terms go in the fields with the most weight:
  - on iOS, the name and subtitle;
  - on Google Play, the title and short description.
- In a market that already brings downloads, keep the words that already drive traffic.
