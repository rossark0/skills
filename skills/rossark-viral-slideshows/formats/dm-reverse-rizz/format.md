# DM chat with reaction faces

A staged Instagram DM that grows one screenshot at a time. It's broken up by black-and-white reaction stills with short captions, and by the app's screen suggesting the next reply. The viewer swipes to find out whether the line works, and the app is the reason it does.

Read from @reverserizzler (an app account for a texting assistant). On 2026-12-12 its post 7709131509055245589 showed 24 slides, 543.2K views on the profile grid, 85K likes, 324 comments, 5133 saves and 856 shares. That's one post from one account with a repeated format, so the evidence is `same_account`.

## Slide pattern (24 slides)

| # | Kind | Role |
|---|---|---|
| 1 | reaction | hook: the situation in 2 lines over a reaction face |
| 2-4 | chat | the opener: story reply, her first answers, his comeback |
| 5 | reaction | caption reacts to the momentum |
| 6 | chat | she tests him |
| 7 | reaction | caption reads her mind |
| 8-9 | chat | he answers; she pushes back |
| 10 | reaction | caption names the push-back |
| 11 | app | **app suggests the reply** to her last message |
| 12-13 | chat | he sends it; she's thrown |
| 14 | mark | big "?" on a confused face, no caption |
| 15-16 | chat | he holds frame; she wavers |
| 17 | app | app suggests the next reply |
| 18-19 | chat | he sends it; she admits he's good |
| 20 | reaction | the peak caption |
| 21 | app | app suggests the closer |
| 22-23 | chat | he sends it; she gives in (number, date), "Double-tap to ❤️" |
| 24 | reaction | payoff: the hook flipped back on her |

The repeating unit is "2 or 3 chat slides, then a reaction or an app slide". To shorten the post to about 12 to 16 slides, keep the hook, one app slide, the "?" slide and the payoff.

## Story beats

1. **Setup with a grudge or a gap.** Her status is above his, or she ignored him (left him on read or on delivered, ghosted him, thinks she's out of his league). The hook states it.
2. **Opener on her story.** A playful line about what she posted. The story thumbnail is a scenery or object photo, never a person.
3. **She tests him** with sarcasm, "who even are you", or "that's creepy".
4. **He reframes calmly**, short and confident, never needy.
5. **She wavers.** "Okay that made me laugh", "No way".
6. **The app writes the turning lines** (slides 11, 17, 21). Each suggestion is exactly the next message he sends.
7. **She gives in** with her number, a date or "text me tomorrow".
8. **Payoff** turns the hook around: "And that's how she got left on read".

The lines have to be the user's own (or freshly written). Never copy the reference account's messages.

## What makes the chat land

A first draft usually fails the same way: "me" gives advice and the other person just objects. Nobody swipes to see a lecture. Check the draft against these:

- **"Me" teases, never preaches.** Short, dry and a little cocky. Cut any line that sounds like a motivational poster ("motivation comes after you start").
- **Play the reverse move.** Push the other way: doubt them, tell them not to bother, bet they can't. Their ego does the convincing, and that's the swipe-worthy tension.
- **Give the other person a personality.** They push back with attitude ("excuse me??", "that was ONE bad month"), not with polite excuses. Their pushback sets up his next line.
- **Every "me" line has a twist,** a callback ("same way you were gonna read 30 pages in january") or an escalation. If a line could be swapped with another without losing anything, rewrite it.
- **Text like a real DM:** lowercase, short, one idea per bubble, two bubbles in a row when the second one lands the joke.
- **The app appears inside the banter,** as a dare or a rule of the game ("you only get 4 lives"), never as a pitch.
- **The payoff flips the hook** and names the real driver ("And that's how spite got them up at 6am").

## Captions

These are reaction captions of 2 to 5 words, in sentence case, with no emoji and no full stop. They do one of three jobs: name what's happening ("She's playing hard to get"), cheer him on ("Power level rising"), or give an inside joke from the faces' world ("It's over 9000"). The hook and payoff use 2 lines, split with `|`.

## Images

- **Reaction faces:** one recognizable character family per post, so the post reads as one meme world. Search phrases that work: "<character> shocked face", "<character> smirk icon", "<character> confused face", "<character> serious face anime", "<character> smug face". Use square or portrait faces with no watermark, sticker, text or white cut-out edge. The face should sit in the upper 60% of the image, because the caption covers the bottom.
- **Story thumbnail:** an aesthetic scene ("matcha latte aesthetic night", "city lights night aesthetic").
- Faces are shown in black and white (a grayscale filter is part of the format). A post can switch to color by changing `_reaction.css`.

## The app

The app slide is the app's own screen. It shows the app's short name and rounded icon from the app kit as the title, the pasted conversation in a dark card, "tap to copy", and the suggested reply in a blue bubble. The title is pink by default. Set `"theme": {"use_app_color": true}` in the post to use the app's own color. This screen only fits apps that really suggest replies. For any other app, use its real screenshots in slides 11, 17 and 21 (`{"kind": "image", "image": "app/screenshots/03.jpg", "fit": "contain"}`), each one picked to answer the chat at that point. The story can be about anything the app helps with (habits, sleep, fitness), as long as the chat is one person talking the other into it. To show the real App Store card, add a `store` slide as slide 25, captioned for example "the app I used|link in bio".

## Slide fields

- `{"kind": "reaction", "image": "<key>", "text": "line|line", "focus": "50% 40%"}`
- `{"kind": "mark", "image": "<key>", "mark": "?", "pos": [855, 445]}`: `pos` is the glyph's top-left corner in the 1200x1200 square. Move it off the face.
- `{"kind": "chat", "messages": ["h1", "h2", "m2"]}`: the visible part of the DM, oldest first. Keep 2 to 5 messages so the text stays big.
- `{"kind": "app", "context": ["m6", "h8", "h9"], "suggestion": "m7"}`

`data.messages` maps keys to `[who, text]`. `who` is `"me"` (purple, right) or `"her"` (grey, left). Two special entries take `null` as the text: `"story"`, which draws the story reply and its thumbnail from `images.story`, and `"tap"`, which draws the "Double-tap to ❤️" hint. Name the keys m1, m2 ... for his messages and h1, h2 ... for hers.

## Avoid

- Presenting the chat as a real result. It's staged.
- Photos of real people anywhere, including the story thumbnail.
- Lines that are mean, sexual or about someone's body. The format works because he stays playful.
