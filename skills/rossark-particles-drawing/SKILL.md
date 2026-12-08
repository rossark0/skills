---
name: rossark-particles-drawing
description: Draws anything as a living cloud of white dots, in a stipple look. Takes any image (photo, illustration, or an SVG the agent writes itself, even line by line while it is still writing), learns its light and dark, subject and relief, and turns it into evenly spread dots that draw in like a pen, turn toward the pointer, part under it and flow into the next drawing without a single dot jumping. Use when an agent or app should draw with particles or dots, when an agent should draw live while it talks, when someone asks to turn an image into a dot or stipple drawing, or when an agent needs a richer way to draw than strokes.
---

# rossark-particles-drawing

Every drawing is made of small white dots on near black. Where the subject is
light, the dots are dense; where it is dark, they thin out. No outlines, no fills,
no colour. A relief under the dots lets the drawing turn like a real object.

## Two ways to get a picture

1. **An image you have** (a photo, a render, a user's upload). Use it as is.
2. **An SVG you write** (no image model needed). This is how an agent draws.
   Write it as a *light map*, not as an illustration:
   - Transparent background (no `<rect>` behind it). The subject is then found
     exactly from the alpha channel.
   - Light where light falls, dark where it doesn't: one light from the upper
     left. Shape every form with gradients (a cylinder = dark, light, mid, dark
     from left to right; a plate = a radial gradient lit up left).
   - No strokes for outlines. Edges come from contrast between a lit form and
     a darker one next to it.
   - Thin wisps (steam, hair, smoke): light strokes with a small Gaussian blur.
   - A dark part on a dark background disappears (the cup's shadowed handle
     did). Lift it with a rim light: a thin lighter edge on the side away
     from the light.
   - Draw big: fill most of the canvas, 800x800 or more.

## Draw live, while the agent talks

An agent can draw in its own reply, with no image model: one svg element per
line on a 100 by 100 box, and the dots grow with every line. A drawing shows up
about 0.5 s after the agent starts writing it and is done a second or two later.

```
@draw cup x50y50 h=60 "espresso cup"
<ellipse cx="50" cy="80" rx="40" ry="9" fill="url(#top)"/>
<path d="M22 40 C24 66 34 78 50 78 C66 78 76 66 78 40 Z" fill="url(#tube)"/>
<path d="M77 46 C92 44 94 64 76 66 L77 60 C86 60 86 50 77 52 Z" fill="url(#tube)"/>
<ellipse cx="50" cy="40" rx="28" ry="7" fill="#eee"/>
<ellipse cx="50" cy="41" rx="24" ry="5" fill="#555"/>
```

In the app, send every reply line that starts with `<` to `liveDrawing(view).line()`
(`tools/live.js`). It checks the line, draws everything so far and shows it
again; `DotView.show` keeps what is there and only draws in the new part.
Hide those lines from the words you show.

Tell the agent, in its prompt:
- After the command line come svg elements, exactly one per line, each complete
  and ending in `/>`. No `<svg>`, no `<g>`, no comments. The drawing ends at the
  next line that is not an element.
- The box is 100 by 100 and the thing fills it, about 6 to 94 on its longest side.
- Light is everything: white becomes dots, dark grey almost none, the background
  stays empty. Light from the top left. Fills from #fff to #444, or the ready
  shades in `SHADES`: `url(#round)` balls and fruit, `url(#tube)` cups, bottles
  and towers, `url(#top)`, `url(#side)`, `url(#glow)` a soft light, `url(#shadow)`
  under things. Ready shades mean fewer words, so faster drawings.
- The silhouette is what makes it read: trace the real proportions and the
  telling curves (a guitar's waist and horns, a bottle's shoulders, a chair's
  legs), never a rounded blob. Keep the main body bright (#ccc or lighter, or a
  ready shade); dark only for holes, gaps and small dark parts. A dark body is a
  dim smudge of dots.
- Paint like a painter: the whole silhouette first, then the big parts, then
  shading and one or two details. 4 to 10 lines, short whole numbers.
- Start the reply with one short sentence, then draw, then say the rest: the
  drawing builds while the words come.
- Draw objects, tools, food, plants, buildings, vehicles and symbols this way.
  Animals and people look wrong drawn by hand: use a photo for them (below).

Each reply starts on a clean canvas: its first new drawing takes the last
reply's away, its dots flowing into the new one. A drawing with a name already
on screen turns into the new version instead (a seed, then a sprout). Give the
agent a way to keep the scene when it adds to it (`@keep`). Leaving the clearing
to the agent fails: it forgets, and a guitar gets drawn on top of a book.

## Photos of real things

For animals, people and famous things, find a photo (an image search API) and
turn it into dots. What made photos work:
- **Cut the subject out first.** On a Mac, Vision's
  `VNGenerateForegroundInstanceMaskRequest` lifts the subject in a few hundred
  ms; keep only the biggest instance (one cello, not the two in the photo). A
  cut-out photo needs no depth model, so it is dots in under 100 ms.
- **Try a few photos, keep the clearest.** Score each: cleanly cut out, fills a
  fair part of the frame, near the middle, not running off the sides or the
  top. The bottom edge doesn't count: a portrait ends at the shoulders.
- **People:** ask for a photo of the person themselves (a flag the search turns
  into "people first"), or "Kanye West" brings back a sneaker. Public figures are
  fine to show; say so in the agent's prompt, or it may refuse.
- **Equalize tones** (`equalize`, 0.6 by default): tones also go by their rank
  over the subject, so dark skin, dark clothes or one bright shirt keep the face
  readable. Use 0 for drawings, whose greys are meant as drawn.
- Name the thing, not the activity: "basketball ball", not "basketball".

## Run it

```
node ~/.claude/skills/rossark-particles-drawing/tools/dots.cjs <image or svg> [more] [options]
  --out DIR      where to write (default ./dots-out)
  --dots N       how many dots (default 22000; 15-25k is the sweet spot)
  --mask M       auto | alpha | plain | depth | person | none
  --depth D      auto | model | pillow | flat
  --relief R     how deep, in drawing heights (default 0.3)
  --invert       dark ink becomes light dots (line art, logos on white)
  --open         open it live in the browser instead (several images morph into each other)
```

For each image it writes `<name>.dots.json`, `<name>.dots.png` (at rest, full
size) and `<name>.dots-turn.png` (at rest, turned left, right, up). A run takes
about 12 s (about 18 s with the depth model). The first model run downloads it once.

Open both PNGs and look before you show anything. Judge the full-size one: a
shrunk preview makes the dots look grey.

HEIC and TIFF are converted with `sips`. Images are served only to a local
headless Chrome on 127.0.0.1, never uploaded. Only the models come from public
CDNs. Needs Chrome and puppeteer-core (`npx -y puppeteer-core --version` once).

## What auto picks

- **Subject (mask).** Tried in this order:
  1. `alpha`: the image has transparency.
  2. `plain`: a flat background touches the border. The most common border
     colour only counts if it is *smooth* along the border, because a furry
     subject covering the border is not a background.
  3. `depth`: in a photo, the near half by depth.
  4. Otherwise the whole image, fading out toward its edges.
  - `person` uses MediaPipe's selfie segmenter, for people.
- **Relief (depth).** For photos without a plain background: `model` (Depth
  Anything v2 small, in the browser). For flat art and cut-out subjects:
  `pillow`, a soft dome inflated from the silhouette. `flat` is a card with no relief.

## The method

This is what made lou's face work. Keep it when you change anything:

1. **Tone drives density.** Grey is stretched between the 1st and 99th
   percentile *over the subject*. It is balanced so the subject's middle tone
   sits mid-curve (gamma 0.7 to 1.5), then goes through smooth(0.18, 0.82).
2. **Even spread as seen from the front.** Dots are thrown evenly in 2D (Poisson
   dart throwing), then lifted onto the relief. If you spread them in 3D,
   steep sides bunch into bright rims.
3. **Stipple.** Each dot has its own random threshold. It shows as
   smooth(th - 0.07, th + 0.07, light), so tone reads as density, not as dim dots.
4. **Turning.** Light changes with the turn: relight = 1 + 1.2 x (lit now - lit
   at rest), clamped 0.3 to 1.4. Dots that a turn squeezes together thin out by
   nz_now / nz_rest, so the density stays the picture's.
5. **Never a hard edge.** The mask is feathered, and where the subject runs off
   the image it fades out. Where one surface meets another, they share depth at
   the seam and spread their dots together, so the seam gets no extra dots. When
   lou's hair and face were two surfaces, they read as a mask in front of a head.
6. **NO TELEPORT, and draw like a pen.** Dots fly at no more than 18 px per
   frame and fade in and out. When the drawing changes (`DotView.show`, see
   `LIVE`): a dot already in place (within 0.7 spacings) stays exactly there and
   only takes the new light; dots close by slide over; spare dots fly to the new
   parts; the rest appear where they land, a few px back along the stroke, in a
   sweep from the top left, fading in over 0.3 to 0.4 s. Dots with no place drift
   and fade. Never reshuffle every dot on each change: it reads as slow and
   cranky, and a drawing growing line by line turns to mush. Check with a
   per-frame audit (each dot has an id in `view.ids`): max move under 25 px, no
   pop in or out while visible. Time it against the frame clock, not
   `performance.now()` taken later in the frame, or the audit shows skips that
   are your own.
7. **All white.** Ink (0.96, 0.96, 0.95) on #1b1b1b, 1.2 css px dots.

## Use the dots in an engine

`<name>.dots.json`: `{ kind: "dots", aspect, spacing, n, layout, data }`.
`data` is base64 Float32 with 8 numbers per dot: x, y, z, nx, ny, nz, tone,
threshold. The drawing is 1 tall and centred, y points down, z points toward you.

In a browser, use `tools/dots.js` directly:

```js
import { learn, place, unpack, DotView } from "./dots.js";
const view = new DotView(canvas);
view.show(place(await learn("cup.svg"), { dots: 22000 }));
// or a baked one: view.show(unpack(await (await fetch("cup.dots.json")).json()));
view.show(nextSet); // reorganizes into the next drawing
```

`DotView` handles the pen-style draw-in, the slow sway, turning toward the pointer,
looking back at you after the pointer has rested 1.8 s, and parting under the
pointer. To embed only the look, copy `place` and the alpha math in `frame()`.

## Limits

- Fine texture smaller than about 3 dot spacings (sunflower seeds, small
  print) turns into noise. Pick subjects that read by their big light and
  dark, or crop closer.
- Text is better drawn as its own dots along the glyphs than as a picture of text.
- The depth model guesses relief. For a person's face, a face mesh (MediaPipe
  Face Landmarker) beats it.
- Drawn by hand, a thing is only as good as the svg the agent writes. Animals and
  people need photos.
- Local image models (FLUX and the like) are too slow for this on a laptop
  (80 to 110 s a picture on a 16 GB Mac, and it swaps): the agent's own svg is
  20 to 40 times faster.
