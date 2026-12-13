<img width="900" alt="Six slides from one post made with this skill: black-and-white Goku and Vegeta reaction faces with captions like 'Power level rising' and 'It's over 9000', between dark Instagram DM screens and the app's reply screen" src="assets/hero.jpg" />

# Viral Slideshows For Your App

For app founders and marketers who want TikTok and Instagram carousels that already work.

Give your agent an App Store link and a format, and it makes a finished carousel: every slide rendered, a caption with hashtags, and a preview you can swipe through like TikTok. The formats come from real posts by app accounts that went viral. The skill copies their structure, not their content, and makes it about your app.

The slides above are from one post made with this skill, in the DM reverse rizz format with Dragon Ball reaction faces.

## Install

```bash
npx skills add rossark0/skills
```

Then ask your agent something like:

> make a post for my app https://apps.apple.com/us/app/... in the ranked-cards format, about new year's resolutions

The first run sets up a Python environment in your project with `bash scripts/setup.sh`. It needs Python 3 and Google Chrome.

## Why use it?

Agents make slideshows that look made by an agent. You get stock photos, a big headline, five generic tips and a "download now" at the end. Nobody stops scrolling for that.

The carousels that do get views follow formats that app accounts repeat because they work: questions you send to a friend, rankings people argue about in the comments, staged DMs. This skill rebuilds those formats as templates, and does the rest of the work:

- **Your real app.** From the App Store link it pulls your icon, the store card as it looks on an iPhone, your screenshots, your name, rating and brand colors. So the slides show your app, not a placeholder.
- **Proven formats first.** When you don't name a format, it picks one with real views behind it and says which post it was built from.
- **Any format you bring.** Paste a TikTok link or a few screenshots and it reads every slide, builds templates for it, and compares its render with the original until they read as the same format.
- **Images.** It searches Pinterest with [pinscrape](https://github.com/iamatulsingh/pinscrape), drops watermarked, small and duplicate images, and logs where each one came from.
- **It checks its work.** After rendering it looks at every slide for clipped text, text over a face, bad line breaks and type too small to read on a phone, and re-renders only what it fixes.

## How it works

1. **Get the app.** Your App Store link gives the icon, store card, screenshots and colors.
2. **Pick the format.** One of the built-in formats, or a new one built from a post you bring.
3. **Write the post.** One JSON file holds the story, the text on each slide, which image goes where, and the caption. It keeps to what your app really does.
4. **Find images.** Pinterest searches, filtered, on a numbered contact sheet to pick from.
5. **Render.** Each slide is an HTML page, captured by headless Chrome at the format's size.
6. **Check and fix.** A grid of all slides, then a close look at any slide that could be wrong.
7. **Hand over.** Numbered JPGs ready to upload, and a swipeable preview page.

## Formats

Each format is a folder with a template for each kind of slide and a `format.md` recipe: how many slides, the story beats, the caption style and what not to copy.

### Question cards

<img width="640" alt="Pastel question cards: two cover slides, one question with a highlighted word, and a final slide that says to search the app on the App Store" src="assets/question-cards.jpg" />

Plain pastel cards with a progress bar, one question per slide, made to be sent to one person. Ends with a slide that shows what to search on the App Store. Read from [@lucasmila19](https://www.tiktok.com/@lucasmila19/photo/7716644468773981470) (517K views). 6 app accounts run this format, with top posts from 95K to 589K views. 1080×1440.

### Ranked cards

<img width="640" alt="Yellow ranking slides with the app's logo on top: a cover with the twelve zodiac symbols, two ranked signs with a big symbol in the corner, and an outro with the app's screen" src="assets/ranked-cards.jpg" />

A ranking in the app's brand color, the logo on every slide, one item per slide with a big symbol or picture, and the app as the way out at the end. Read from [@lora.wrld](https://www.tiktok.com/@lora.wrld/photo/7715167871944363278) (190K views). 5 app accounts run ranking carousels. 1080×1350.

### DM reverse rizz

<img width="560" alt="Dark Instagram DM slides with purple and grey bubbles, and an app screen between them" src="assets/dm-reverse-rizz.jpg" />

A staged Instagram DM where one person talks the other into something, broken up by black-and-white reaction faces and the app's own screens. Read from [@reverserizzler](https://www.tiktok.com/@reverserizzler/photo/7709131509055245589) (542K views). 1080×1920. The top of this page shows a full example with Dragon Ball faces.

### Text on photo

Aesthetic photos with one line each, and the app at the end. A generic starting point, not read from a proven post. The skill only uses it when you ask for it.

## Rules it keeps

- **No real people.** No photos of identifiable people, including celebrities, on any slide.
- **No fake proof.** Staged chats and rankings read as entertainment, never as real results. No invented statistics.
- **Structure, not content.** It never copies a creator's words, photos, face or voice.
- **Image rights.** Characters and most Pinterest images belong to someone else. The skill says so, and `sources.csv` lists where every image came from. Use your own or licensed images for paid ads.
- **Read only.** It reads reference posts and never signs in, likes, follows or posts for you.

## Limits

- It makes photo carousels, not videos, and doesn't pick the sound. Add the sound in TikTok when you upload.
- It has to see every slide of a reference post. If TikTok won't load it, it asks for screenshots.
- Custom illustrations, 3D and hand lettering come out close, not exact.
- Images come from Pinterest, your screenshots or your own photos. It doesn't generate images.
- App kits come from the App Store. For an app that isn't there, it works from the name alone.

## Reference

- **[SKILL.md](./SKILL.md)**: The skill. The full workflow and the rules.
- **[references/formats.md](./references/formats.md)**: How to build a new format from a reference post.
- **[formats/](./formats)**: The built-in formats, each with templates, a recipe and an example post.
- **[scripts/app_kit.py](./scripts/app_kit.py)**: App Store link to icon, rounded icon, store card and page (phone view), screenshots and `app.json`.
- **[scripts/grab.py](./scripts/grab.py)** and **[scripts/sheet.py](./scripts/sheet.py)**: Pinterest searches with filters and a numbered contact sheet.
- **[scripts/render.py](./scripts/render.py)**: Post file and format to numbered slides.
- **[scripts/grid.py](./scripts/grid.py)** and **[scripts/compare.py](./scripts/compare.py)**: All slides in one image, and a reference slide beside your render.
- **[scripts/slideshow.py](./scripts/slideshow.py)**: A self-contained swipeable preview page.
