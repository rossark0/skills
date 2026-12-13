# Making a format

A format is a folder that teaches `render.py` how to draw one kind of post. Make one whenever the user brings a post, account, set of slides or blueprint whose look no existing format covers. After that, every new post in that format is just a post file.

```
formats/<format-id>/
  format.json     id, name, summary, canvas, kinds, theme, source
  format.md       the recipe in words: slide pattern, story beats, caption style, what to avoid
  <kind>.html     one Jinja template per slide kind (reaction.html, chat.html, quote.html ...)
  _*.html/_*.css  shared pieces the kinds include (optional)
  assets/         images the format always uses, such as a UI overlay (optional)
  example.post.json
```

New formats go in the project's `formats/` folder; `render.py` looks there first, then in the skill's `formats/`. If the user wants a format kept for later projects, copy its folder into the skill's `formats/`.

## 1. Read the reference

You need every slide at a size where text is legible. Count slides against the post's own counter, because long carousels lazy-load. If the `rossark-format-blueprint` skill is available, use it to write the blueprint first: it captures the slide roles, text patterns, where the app shows up and the post's numbers, and this step becomes reading that file. Without it, note for each slide: its role (hook, setup, reaction, proof, app, payoff, CTA), what the image is, where text sits, its size, weight and style, and how many lines.

From TikTok, read slide images from the page (the DOM) in a tab you open yourself. Don't click around in the user's own tabs, and don't work around a login wall. If the page won't give the slides up, ask the user for screenshots.

Then group the slides into **kinds**: slides that share a layout and differ only in content. A 24-slide post usually has 3 to 6 kinds. The repeating unit matters too (for example "two chat slides, a reaction, an app slide"), because it tells you how to make the post longer or shorter.

## 2. Write format.json

```json
{
  "id": "quote-on-photo",
  "name": "Quote on a moody photo",
  "summary": "One sentence: what the format is.",
  "canvas": { "width": 1080, "height": 1920, "scale": 1, "background": "#000000" },
  "kinds": { "hook": "hook.html", "quote": "quote.html", "app": "app.html" },
  "theme": { "accent": "#ff4a78" },
  "source": { "platform": "tiktok", "handle": "@...", "url": "...", "read_on": "YYYY-MM-DD", "views": "as shown", "likes": "as shown" }
}
```

- `canvas` is what the slide is saved at. Keep 1080x1920 (TikTok full screen) unless the reference is clearly another shape. For 4:5 Instagram carousels, use 1080x1350.
- `kinds` maps each kind name to its template. If you leave a kind out, `<kind>.html` is used. The shared kinds `store` and `image` (in the skill's `templates/kinds/`) work in every format without being listed.
- `theme` holds the format's colors. A post can override any of them with its own `"theme"`.
- Copy the post's numbers exactly as shown, with the date you read them. Never estimate one.

## 3. Write the templates

Each template extends `base.html` and fills its `style` and `body` blocks:

```html
{% extends "base.html" %}
{# slide: {"kind": "quote", "image": "bg", "text": "line one|line two"} #}
{% block style %}
.bg { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: brightness(.7); }
.q  { position: absolute; left: 90px; right: 90px; top: 50%; transform: translateY(-50%);
      font-family: Inter, var(--sys); font-weight: 700; font-size: 72px; line-height: 1.25; text-align: center; }
{% endblock %}
{% block body %}
<img class="bg" src="{{ img(slide.image) }}">
<div class="q">{{ slide.text | lines }}</div>
{% endblock %}
```

Always put a comment at the top that shows the slide's fields. The next person writes post files from it.

What a template can use:

| Name | What it is |
|---|---|
| `slide` | this slide's object from the post file. Use `slide.x is defined` or `slide.x \| default(...)` for optional fields: a missing field is an error, on purpose |
| `n`, `total` | this slide's number and the slide count |
| `data` | the post's free-form `data` (messages, list items, quotes ...) |
| `post` | the whole post file |
| `app` | the app kit: `name`, `short_name`, `subtitle`, `developer`, `rating`, `rating_count`, `price`, `genre`, `accent`, `accent_on_light`, `accent_on_dark`, `text_on_accent`, and the file URIs `icon`, `icon_rounded`, `store_header`, `store_page`, `screenshots[]`. Without a kit, only the name fields are set and the URIs are empty |
| `theme` | the format's theme merged with the post's |
| `canvas` | `width`, `height`, `scale`, `background` |
| `img(key)` | file URI for `post.images[key]`, or for a path given directly |
| `asset(path)` | file URI for a file inside the format folder |
| `\| lines` | turns `"a\|b"` into two lines |

What `base.html` gives you:

- Inter in every weight and in italic (from Google Fonts), and the system font stack as `var(--sys)`. On a Mac that is SF Pro, which is right for anything that imitates an iPhone screen.
- `.center`: a full-canvas box that centers its child.
- `data-fit` on an element scales it to fit the canvas after layout. This is how "a screenshot shown on a black 9:16 screen" works. Design the piece at its natural size (an iPhone screenshot is 1170 px wide, a square photo 1200 px) and let fit scale it. `data-fit="width"` fills the width instead.
- `data-tight` on a chat bubble shrinks it to its longest wrapped line, as real bubbles do.
- The renderer waits for fonts and for every `<img>`. Use `<img>`, not CSS background images, or the shot can be taken before the picture arrives.

Write the CSS in real pixels at the size you are drawing. Measure the reference: if a reference slide is 1080 wide and its caption's capital letters are about 50 px tall, the font-size is about 70 px.

## 4. Match the look

Render one slide of each kind from a small test post, then put each one beside its reference slide:

```bash
.venv/bin/python <skill>/scripts/render.py work/test.post.json -o work/test
.venv/bin/python <skill>/scripts/compare.py work/compare.jpg ref/03.jpg work/test/01.jpg ref/05.jpg work/test/02.jpg
```

Look at `work/compare.jpg` and fix the biggest difference first: layout and proportions, then type (size, weight, line height, wrapping), then color and effects (filters, gradients, shadows). Two or three rounds usually get it close. "Close" means a viewer scrolling past would read it as the same format. It doesn't need to be pixel-identical, and it must not copy the creator's own words, photos or face.

`slides/<post>/_html/NN.html` holds the page behind each slide. Open it in a browser to inspect the layout.

## 5. Write format.md and an example post

`format.md` is what the next post is written from:

- the slide pattern as a numbered list of roles and kinds, plus the repeating unit
- the story or argument the format tells, as beats
- the caption style: length, tone and the jobs captions do (react, tease, pay off)
- the images each kind needs, as search terms that tend to work
- where the app comes in, and how
- what to avoid

Use `formats/dm-reverse-rizz/format.md` as the model. Save `example.post.json` with neutral sample content of your own: never the creator's lines.
