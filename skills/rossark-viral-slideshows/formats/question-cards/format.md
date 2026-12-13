# Question cards

Plain pastel cards, one question per slide, made to be sent to one person. A proven app-account format: in the App Formats Vault, 6 different apps run it (Capybara Cards, Closer, Deepen, Flamingo, Penguin Cards, HH Talk), with top posts of 95K to 589K views and three accounts created after June 2026 passing 100K. Built from @lucasmila19's "5 funny questions you've never asked your boyfriend" (516.9K views, 39.5K likes, read 2026-12-12).

Why it works: viewers send it to the person in the hook and post that person's answers in the comments, so it spreads by shares and comments, not by the app. The app only takes the bottom line of each card and the last slide.

## Slide pattern (7 slides, 1080x1440)

| # | Kind | Role |
|---|---|---|
| 1 | hook | a number plus who to ask, with one phrase in a solid pill and one emoji: "5 *funny questions* you've never asked your boyfriend 😭" |
| 2-6 | question | one question per slide, each card the next pastel; the progress bar fills a step each slide |
| 7 | search | 'search "<app>" on the app store', a short reason ("for more questions"), the App Store badge, and a phone with the real search result and screenshots |

## Writing

- **Hook:** a number, the person ("your boyfriend", "your best friend", "your mom"), and a spin ("funny", "unhinged", "before 2027 starts", "at 2 a.m."). Lower case. Pill the spin or the person.
- **Questions:** short, specific, slightly cheeky, about the two people ("what's a habit of mine that's adorable but annoying?"). Each should get a funny answer worth commenting. No yes/no questions.
- **Tie the app in through the questions, softly:** for a non-quiz app, aim the questions at the problem the app solves, and let the last question lead into it (a habits app: "if we made a pact, who quits first?" then "search kairo to make the pact").
- **Caption:** tell them to send it, quote the person's funniest answer, then say to search the app: "send this to your best friend 😭 mine said i'd last 3 days at 6am. search "kairo" on the app store to make the pact".
- Let the text wrap by itself (the template balances lines); use `|` only in the hook.

## Slide fields

- `{"kind": "hook", "text": "5 *funny questions*|you've never asked|your boyfriend 😭", "size": 100}`
- `{"kind": "question", "text": "...", "size": 88, "palette": 0}`: `palette` is optional (default: the slide's position).
- `{"kind": "search", "query": "kairo", "small": "for more questions", "screens": [3, 6, 1], "accent": "#d9782d"}`: `screens` picks app kit screenshots; skip any with photos of real people.
- Theme: `palettes` (bg, ink, track), `palette_start` (which color the hook takes, so covers differ across posts on the profile grid), `search_bg`, and `footer` (default "{app} App").
