# Ranked cards

A ranking carousel in the app's brand color: the app's logo small on top of every slide, a big uppercase title on the cover, then one ranked item per slide in big uppercase type, with one large picture or glyph in a corner, the text and picture swapping sides each slide. Read from @lora.wrld's "Stats about the zodiac signs that just make sense part 2" (12 slides, 190.4K views, 6,190 likes, 138 comments, read 2026-12-13). In the App Formats Vault, 5 apps run ranking or listicle carousels (Lora, kcalm, Fitia, TryToo, Venty), top posts 13K to 190K.

Why it works: everyone looks for their own item (their sign, their order, their city) and comments where it landed, and people tag friends whose item got roasted. Zodiac rankings get the most of this.

## Two things not to copy

- **Photos of famous people.** The reference puts a cut-out celebrity on every slide. Use a glyph (zodiac symbols work on any Mac or Windows font), an object photo, or the app's own art.
- **Made-up statistics.** The reference writes "36% of leos admit to...". Don't invent percentages or surveys. Write the ranking as an obvious joke or opinion ("quits: jan 2"), or use real numbers the user gives you with a source.

## Slide pattern (8 to 14 slides, 1080x1350)

| # | Kind | Role |
|---|---|---|
| 1 | cover | "<things> ranked by <something the app fixes>", optionally a row of glyphs |
| 2 to n-1 | item | rank, name, a tag ("quits: jan 2"), one funny line; the most relatable ones first, the "winner" last |
| n | outro | the app as the way out for everyone who isn't the winner: a title ("not a capricorn?"), one line with a real feature, a real screenshot, "search <app> on the app store" |

## Writing

- Rank by something the app solves (quitting habits, snoozing, screen time), so the outro follows naturally.
- Each line is one joke about the item, under about 12 words, specific to it (gemini: "started 4 habits on jan 1, quit 5 by jan 2").
- Caption: ask where their item landed ("be honest, where did your sign land? 😭"), then the search line.
- Theme: `bg`, `ink`, `soft` (the rank number), `mark` (the glyph color). Default is Kairo-like yellow and near-black; set them to the app's colors.

## Slide fields

- `{"kind": "cover", "text": "...", "glyphs": "♈♉♊♋♌♍♎♏♐♑♒♓", "size": 104}`
- `{"kind": "item", "rank": 1, "title": "gemini", "tag": "quits: jan 2", "text": "...", "glyph": "♊", "image": "<key>", "side": "left|right", "size": 124}`: use `image` (a transparent PNG or an object photo) in place of `glyph` when you have one.
- `{"kind": "outro", "title": "not a capricorn?", "text": "line|line", "cta": "search kairo on the app store", "screenshot": 6}`
