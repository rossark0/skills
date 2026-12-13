# Tips over moody photos

A listicle carousel. A bold hook sits over an aesthetic photo, each following slide gives one numbered tip over another photo, and the app appears as one of the tips (never the first), shown on a phone with its real screenshot. A common app-account format, built here as a starting point.

## Slide pattern (5 to 8 slides)

| # | Kind | Role |
|---|---|---|
| 1 | hook | a number plus a relatable problem, in 2 lines, with an optional small "save this" line |
| 2-3 | tip | real, useful tips that build trust |
| 3 or 4 | app | the app as the next tip: icon, title, one line on what it does, a screenshot |
| next | tip | one or two more tips, so the app doesn't feel like the point |
| last | store | optional: the App Store card with "link in bio" |

## Writing

- Hook: a number, then a problem in the viewer's own words ("4 things that fixed my 2am overthinking"). Lower case reads more native.
- Tips: a title of 2 to 6 words, plus one or two short lines on why it works. Each tip should actually help, even without the app.
- App tip: say what it does in the viewer's terms, not its feature list.

## Images

Use one mood across the post, for example "rainy window aesthetic", "cozy desk night aesthetic", "evening walk aesthetic" or "tea and book aesthetic". Pick portrait images (grab.py's default) with calm areas where the text sits. Leave out people's faces and anything with text in it.

## Slide fields

- `{"kind": "hook", "image": "<key>", "text": "line|line", "small": "...", "focus": "50% 50%"}`
- `{"kind": "tip", "image": "<key>", "number": 1, "title": "...", "text": "...", "focus": "50% 50%"}`
- `{"kind": "app", "image": "<key>", "number": 3, "title": "(default: use <app>)", "text": "...", "screenshot": 1}`: `screenshot` is which of the app kit's screenshots to show.
- Theme: `"theme": {"shade": 0.42, "text": "#ffffff"}`. Raise `shade` when a photo is bright.
