# Video pictures and illustrated worlds — detail

Detail for [video-playbook.md](video-playbook.md). Open when writing `scene`/`illustration`/`doodle` cues, layered worlds, camera, particles or marks.

## Pictures

`scene` and `illustration` are **illustrations, never proof**: a situation or metaphor, never a product screen, a real person, real data or an AI output. Proof slides stay real artifacts ([video-playbook.md](video-playbook.md) › Rules).

**`scene`** (always available, free, no network): flat vector art from `assets/scenes.js` in the theme's colours, so it matches every look (roughened in the paint look).

- **Cast** (≤ 3): `ghost` (the default mascot; `look.mascot` in the config picks the default lead), `person` (`color` = shirt, `skin`, `hair`), `robot` (the AI). Poses: `neutral` · `wave` · `talk` · `point` · `shrug` (with a ?) · `shock` · `think` (hand to chin, thought dots) · `cheer` (sparkles) · `sad`. `point`, `talk` and `wave` turn toward the middle of the frame.
- **`say`**: a speech bubble over that figure, ≤ 8 words. The check fails if a bubble runs off the frame, covers the text or takes more than 3 lines.
- **Layout**: one figure + `text` = text on the left, figure on the right; two or three figures + `text` (or `textAt: "top"`) = text on top. On a busy background the text sits on a plate.
- **Backgrounds**: `plain` (just a floor), `desk` (room with window and shelf), `office` (windows and a whiteboard chart), `city`, `night` (dark), `hills`, `stage` (dark, spotlight), `space` (dark). Or a generated one: `"bg": {"prompt": "a quiet, sunlit library"}` (characters are drawn on top; set `"dark": true` for a dark picture). In `"imageMode": "day"` (SKILL.md §1b) pick the day backgrounds (`plain`, `desk`, `office`, `hills`, `dawn`, `sea`) and keep `night`, `stage`, `space` and `aurora` for the one moment where the dark is the point (the low point, a quiet night scene).
- Use: the hook's everyday moment ("you ask the AI to fix one thing…": a person `shrug`, the robot `think`), an analogy, the catch (`shock`, `sad`), a win (`cheer`), the subscribe lead-in (the ghost `wave`). About one slide in five; never two scenes in a row with the same background and cast.

```markdown
> SLIDE {"layout":"scene","bg":"office","cast":[{"who":"person","pose":"shrug","say":"Why did it do that?"},"robot:think"],"props":["server"]}
```

**`illustration`** (only when the user chose generated illustrations in §1b): `scripts/gen-images.mjs` sends the cue's `prompt` with the look's image style (`style.mjs` › `imageStyle`; the config's `look.imageStyle`, a preset or `$W/style.json` can set its own) to the OpenAI Image API (model = the config's `models.image`, 1536×864; key = `OPENAI_API_KEY`). Write the prompt as a scene ("the ghost mascot sorting a mountain of support tickets into three neat piles"), never with words to render: the slide adds the text. Match `imageMode`: in `day`, set the scene in daylight or a well-lit room on a light background (the generator adds a light-lighting line too), and save night for a line that is about the night. Until the picture exists, `--slides` shows a placeholder and the full render exits 2. Use it for the two or three moments that deserve a richer picture (the hook, the big turn), not as wallpaper; in Story teller mode, every sentence gets one ([video-storyteller-detail.md](video-storyteller-detail.md)).

## Illustrated worlds: depth, camera, particles, marks

The animated-explainer look (`illustrated-explainer` preset, but any look can use them): full-bleed pictures in depth layers, a slow camera that moves through them with parallax, floating particles, and pins or glowing paths drawn over the picture. They work on `scene` and `illustration` slides; `fx` works on any slide.

**Layered worlds (free).** `bg: "aurora"` (polar night, stars, glowing aurora; dark), `"sea"` (dusk sea, wave bands with bright crests, an ice floe to stand on) and `"dawn"` (golden-hour valley, misty ridges, a big low sun) are flat-vector backgrounds built in depth layers from the theme's colours. The cast stands on the nearest layer, so feet never slide while the camera moves.

**Layered illustrations (generated).** `layers` replaces `prompt`: the first is the backdrop (sky, distant scenery, ground plane; generated opaque), the others cut-outs on a transparent background (a foreground rock, a midground island), each with a `depth` from 0 (far) to 1 (near; default: spread evenly) and an optional `blur` in px for a foreground out of focus. **Cut-outs come back centred in their frame, whatever the prompt asks**: place each one with `x`, `y` (where its centre goes in the 1920×1080 frame) and `scale` (its size; 1 = as generated), e.g. `{"prompt": "…", "depth": 1, "x": 1300, "y": 600, "scale": 0.7}`, then put the ring on that spot and the cast on the empty side. Look at the slide (`--slides`) before trusting a ring. `gen-images.mjs` makes one picture per layer (each billed). `src` works per layer too. Put characters in with `cast` (as on a `scene`), not in a prompt: drawn by the renderer, the mascot is the same in every shot and acts out its pose.

```markdown
> SLIDE {"layout":"illustration","layers":[{"prompt":"a polar sea on a clear morning under a pale blue sky, distant icebergs","depth":0},{"prompt":"a tall snowy island in the middle distance","depth":0.5},{"prompt":"snowy foreground ice in the lower corners","depth":1,"blur":3}],"cast":["ghost:point"],"marks":[{"ring":[960,470],"r":150}],"camera":{"to":[960,470],"zoom":1.25},"fx":"snow"}
```

**`camera`** (needs animations): one slow move over the whole slide; near layers move more than far ones.

| Value | Move |
| --- | --- |
| `drift` | a gentle push-in with a slight pan (what `auto` picks) |
| `push` · `pull` | zoom in · out (10 %) |
| `pan-left` · `pan-right` | the camera travels sideways (follow a path, a journey) |
| `rise` · `sink` | the camera tilts up · down |
| `{"to": [x, y], "zoom": 1.25}` | push into a point: the pin or ring the voice is on |
| `none` | no move |

`style.json` `"camera": "auto"` (the `illustrated-explainer` default) drifts every `illustration` and every scene on a layered world; a cue's own `camera` always wins; `--camera` overrides for one run. Other looks have no camera unless a cue asks.

**`fx`** (particles; a name or a list): `snow`, `dust` (warm motes rising), `bokeh` (big soft lights drifting), `stars` (twinkles), `sparkle` (four-point glints: a win, a reveal), `rain`, `embers`. One or two per slide, matched to the world: `snow` or `stars` at night, `dust` or `bokeh` by day.

**`marks`** (coordinates in the 1920×1080 frame; they sit on the picture's back layer and move with it; on a `scene` they go between the background and the cast):

| Mark | Draws |
| --- | --- |
| `{"pin": [x, y], "label"?: "Base camp"}` | a map pin that drops in, with an optional 1–3 word tag |
| `{"ring": [x, y], "r"?: 120}` | a glowing ring that opens and keeps pulsing |
| `{"path": "M… C…"}` | a glowing line (SVG path) that draws itself |
| `{"arrow": [[x1, y1], [x2, y2]], "bend"?: 0.22}` | a curved arrow that draws itself |
| `{"tag": [x, y], "text": "3,000 km"}` | a small label |

Each takes `color` (default: the accent; `"#fff"` glows best on dark pictures). They appear one after another (≈ 0.4 s apart), so order them as the voice mentions them. ≤ 5 per slide; keep them clear of the cast and the text. The check fails on a mark outside the frame. `marksDepth` (0–1) puts them on another layer.

Marks, particles and the camera are **drawings over an illustration**, not data: a pin on an illustrated map is fine; a chart of real numbers is still a `number` or `table` slide.
