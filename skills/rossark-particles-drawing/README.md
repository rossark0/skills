<img width="720" alt="lou, a face made of thousands of small white dots on a dark background, with long hair framing it" src="https://github.com/rossark0/rossark-particles-drawing/raw/main/assets/lou.png" />

# Drawing With Particles

For designers and engineers who want an agent to draw, not just talk.

This is lou. Her face is thousands of small white dots, and so is everything she draws. Where something is light the dots crowd together, and where it's dark they thin out. A relief under the dots lets each drawing turn toward your pointer like a real object, part under it, and flow into the next drawing without a single dot jumping.

The skill turns any image into dots like these: a photo, an illustration, or an SVG the agent writes itself, even line by line while it is still writing its reply.

<a href="https://github.com/rossark0/rossark-particles-drawing/raw/main/assets/demo.mp4">
<img width="560" alt="Photos of a tiger, a red fox, a lion, an elephant, the Statue of Liberty, a golden retriever and a cat, each drawn in white dots, flowing from one into the next and turning to follow the pointer" src="https://github.com/rossark0/rossark-particles-drawing/raw/main/assets/demo.gif" />
</a>

Real photos drawn in dots, one flowing into the next and turning to follow the pointer. Rendered with the engine in this repo ([MP4](https://github.com/rossark0/rossark-particles-drawing/raw/main/assets/demo.mp4)).

## Install

```bash
npx skills@latest add rossark0/rossark-particles-drawing
```

## Why use it?

Agents draw badly. Ask one to show you something and you get stiff strokes, flat clip art, or a 30-second wait for an image model.

Dots fix most of that. Every subject gets the same look, so a cup, a fox and a portrait sit together on one canvas. A rough drawing still reads, because light and shape carry it, not line quality. And it's fast: the agent writes a few lines of SVG while it talks, and the drawing builds in dots as each line arrives. The first dots show about half a second after it starts drawing, and the drawing is done a second or two later.

<img width="720" alt="A cup on a saucer and a lighthouse, each drawn in white dots from six lines of SVG written by an agent" src="https://github.com/rossark0/rossark-particles-drawing/raw/main/assets/live.png" />

Both drawings above came from six lines of SVG each, written by an agent mid-reply.

The motion matters as much as the picture. When a drawing grows or changes, dots already in place stay put, dots close by slide over, and the new part is drawn in like a pen, sweeping from the top left. Nothing teleports: no dot moves more than 18 px in a frame, and none pops in or out.

## Reference

- **[SKILL.md](./SKILL.md)**: The skill. How to draw live while the agent talks (with the prompt rules that make its SVG read well), how to get clean photos of animals and people, the method behind the dots, and its limits.
- **[dots.js](./tools/dots.js)**: The engine, for the browser. `learn` finds an image's light, subject and relief, `place` spreads the dots, and `DotView` draws them on WebGL2: the pen-style draw-in, turning toward the pointer and parting under it.
- **[live.js](./tools/live.js)**: Live drawing. Feed it the agent's reply line by line, and it redraws in dots after every SVG element. Includes `SHADES`, ready-made light gradients the agent can use in fewer words.
- **[dots.cjs](./tools/dots.cjs)**: A command line tool. Turns images into dot files and PNGs, or opens them live in the browser. Images stay on your computer.

## How it works

1. **Tone drives density.** The image's grey, stretched over the subject, decides how many dots land where.
2. **Even spread.** Dots are thrown evenly as seen from the front, then lifted onto the relief, so steep sides don't bunch into bright rims.
3. **Stipple.** Each dot has its own threshold, so tone reads as density, not as dim dots.
4. **Turning.** Light shifts as the drawing turns, and dots squeezed together by the turn thin out.
5. **No teleport.** Every change flows, dot by dot, and a per-frame audit checks it.

## Credits

The demo is drawn from these photos on Wikimedia Commons. It is a derivative of them and is shared under CC BY-SA 4.0.

- Tiger: [Charles J. Sharp](https://commons.wikimedia.org/wiki/File:Bengal_tiger_(Panthera_tigris_tigris)_female_3_crop.jpg), CC BY-SA 4.0
- Red fox: [ClaudiaTen](https://commons.wikimedia.org/wiki/File:Portrait_of_a_red_fox_in_Rautas_fj%C3%A4llurskog_(4%C3%973).jpg), CC BY-SA 4.0
- Lion: [Giles Laurent](https://commons.wikimedia.org/wiki/File:020_The_lion_king_Snyggve_in_the_Serengeti_National_Park_Photo_by_Giles_Laurent.jpg), CC BY-SA 4.0
- Elephant: [Bernard DUPONT from FRANCE](https://commons.wikimedia.org/wiki/File:African_Elephant_(Loxodonta_africana)_male_(17289351322).jpg), CC BY-SA 2.0
- Statue of Liberty: [AskALotl](https://commons.wikimedia.org/wiki/File:Front_view_of_Statue_of_Liberty_(cropped).jpg), CC0
- Golden retriever: [Janneke Vreugdenhil, derivative by Anka Friedrich](https://commons.wikimedia.org/wiki/File:Golden_Retriever_Dukedestiny01_drvd.jpg), public domain
- Cat: [Alvesgaspar](https://commons.wikimedia.org/wiki/File:Cat_November_2010-1a.jpg), CC BY-SA 3.0

## License

MIT for the code. The demo video and GIF: CC BY-SA 4.0, see Credits.
