# Video layouts, look and diagrams — detail

Detail for [video-playbook.md](video-playbook.md). Open when writing cues beyond the common layouts, choosing/extending a look, or drawing a `flow` diagram.

## Layouts

| `layout` | Use for | Fields |
| --- | --- | --- |
| `statement` | the line to remember; hooks, catches, turns | `text` (`\n` for the break), `highlight` (exact substring), `sub`, `theme: "dark"` for punches (`"light"` in a dark look), `size` |
| `points` | lists, roadmaps, steps | `title`, `points` (≤ 5; `**bold**` ok), `current` (index to highlight, others dimmed), `done` (first n ticked) |
| `flow` | a diagram: how things connect, a process, a loop, a concept and its parts | `title`, `nodes` (≤ 7: a string or `{text, sub?, id?, tone?: "accent"\|"dark"}`), `links` (`[from, to, label?]` by id or index; default: a chain), `shape` (`auto` · `cycle` · `hub`), `direction` (`row` · `column`), `on` (ids to highlight), `arrows: false`, `dots: false`, `bg` (a scene background), `reveal: "build"`; see "Diagrams" |
| `number` | one real number, or a before → after | `value`, `from`, `label`, `title` |
| `meter` | bars that fill: credits left, a score, before vs after | `title`, `meters: [{label, value, from, max, suffix, tone, icon}]` (≤ 4), `sub`; see [video-overlays-detail.md](video-overlays-detail.md) |
| `grid` | a wall of options that narrows to the few that matter ("20 tools, you need 4") | `cards` (4–24: a title, or `{title, stat?, icon?}`), `title`, `counter` (a word: "12 repos" counts up as the wall fills, then turns to "4 of 12"), `focus` (indices from 0 or titles: pulled forward, the rest blur and dim), `focusAt` (the word of its voiceover, or seconds, when the pull lands; default: right after the wall fills), `cols` |
| `versus` | two sides compared: without vs with, before vs after, cheap vs dear | `a`, `b` (each `{label, value?, prefix?, suffix?, text?, demo?: "ball" \| "bar", ease?: "linear" \| "smooth" \| "bounce" \| "back", max?}`: a ball crosses its track with the side's easing, a bar fills to `value`/`max`, a value counts up), `win` (`a` or `b`: lit, ticked; the other dims), `focusAt` (when the winner lights up), `title`, `vs` (the middle badge, "VS") |
| `table` | real rows from a sheet, a checklist | `title`, `columns`, `rows` (≤ 8; a cell `"[text]"` renders as a pill), `mark` / `cut` (row indexes), `note`, `textSize` |
| `doc` | real text: a file, a prompt, instructions | `title`, `file` (label in the window bar), `lines` (≤ 10), `on` (line indexes to highlight; others fade) |
| `fields` | a real record: CMS fields, settings | `title`, `fields: [{k, v, n?, bad?}]` (`n` = a note like "51 chars ✓") |
| `chat` | a prompt the viewer can copy | `title`, `bubbles: [{role: "user" \| "ai", text}]`, `note` |
| `image` | a real screenshot or picture | `src` (path relative to `$W`, e.g. `assets/step-1.png`), `title`, `caption`, `alt` |
| `screen` | a real product screen, animated like a demo (counts as proof) | `shot` (captured by `capture-screens.mjs`) + `state`, or `src` (a file, or `{state: file}`) + `boxes`; `move` (`zoom` · `spot` · `cursor` + `click` · `then`; one step or a list), `frame` (`browser` · `window` · `phone` · `none`), `treat` (`tint` · `duotone` · `sketch`), `focus`, `title`, `caption`, `source`; see [video-screens-detail.md](video-screens-detail.md) |
| `mock` | a UI recreated in the look, labelled "Recreated from …" (never proof) | `app`, `page` (`url`, `nav`, `active`, `crumbs`, `heading`, `tabs`, `tab`, `blocks`, `cols`, `dialog`, `toast`), `states` (`{name: partial page}`), `move`, `title`, `caption`; see [video-screens-detail.md](video-screens-detail.md) |
| `point` | one point, full screen (what `reveal:"one"` makes) | `n`, `of`, `text`, `title`, `highlight`, `sub`, `size` |
| `word` | 1–3 huge words: punches, turns (pace 4–5) | `text`, `highlight`, `sub`, `theme: "dark"`, `size` |
| `quote` | a line someone said or wrote (story look) | `text`, `by`, `size` |
| `doodle` | a hand-drawn MS Paint-style picture (paint look): analogies, scenes, objects | `draw` (one of `sheet` · `pages` · `brochure` · `robot` · `camera` · `checklist` · `magnifier` · `question` · `button` · `browser` · `person` · `trash` · `clock` · `warning` · `bulb` · `book` · `score` · `refresh` · `tag` · `inbox`), `text` + `highlight` beside it, `sub`, `caption` (under it, when there's no text) |
| `scene` | a picture with characters: situations, analogies, reactions, the catch | `bg` (`plain` · `desk` · `office` · `city` · `night` · `hills` · `stage` · `space`, the layered worlds `aurora` · `sea` · `dawn`, or `{"prompt": "…", "dark"?: true}` for a generated one), `camera`, `fx`, `marks` (see [video-pictures-detail.md](video-pictures-detail.md)), `cast` (≤ 3: `"ghost:wave"` or `{who, pose, say?, color?, skin?, hair?, size?}`), `props` (≤ 3: `laptop` · `plant` · `chart` · `books` · `bulb` · `trophy` · `boxes` · `papers` · `server`, or `{prop, at: "left"\|"right"\|"center"\|x}`), `text` + `highlight`, `sub`, `textAt: "top"` |
| `illustration` | a generated picture, full-bleed (only with generated illustrations on) | `prompt` (what to draw; no text in it), or `src` (a picture you have in `$W/assets/`), or `layers` (backdrop + cut-outs), `cast`, `camera`, `fx`, `marks`, `text` + `highlight` on a plate, `at` (`bottom` · `top` · `left`), `sub` |
| `subscribe` | the mid-hook and outro ask | `text` (headline), `sub`, `button` ("Subscribe"), `done` ("Subscribed"); see [video-playbook.md](video-playbook.md) › Subscribe and end screen |
| `end` | the outro, leaves room for YouTube end-screen elements | `text` (top line only); held ≥ 20 s |
| `chapter` | automatic before each idea; don't write it | |

## Look

Every look is a preset folder in `../styles/` (`style.json` + `style.md` + local reference `images/`; see `styles/README.md`); `$W/style.json` names it with `"preset"` and can override any field. The kinds of look underneath:

- **`brand`**: the channel's palette, fonts and logo from the project config (`look`), the logo and wordmark top-right, the progress bar, "Idea n of N" labels.
- **`story`** (no branding): the `theme` in `style.json` replaces the palette and fonts. There's no logo, wordmark or progress bar, the labels are quieter ("Chapter n"), and there's a grain + vignette texture. It suits narrative scripts: more `statement`, `word` and `quote`, fewer lists. The inspiration folder is a **style reference only**; its images never appear on screen. Proof slides (`doc`, `table`, `chat`, `image`) still use real artifacts, in the theme's colours.
- **`paint`** (`"texture": "paint"`, used by `documentary-explainer`): an MS Paint-style hand-drawn look. White canvas, hand lettering (Permanent Marker for headlines, Patrick Hand for text, bundled in the preset under OFL/Apache), thick wobbly ink borders on cards, a yellow marker highlight (`theme.marker`), and `doodle` slides drawn from `assets/doodles.js` (flat Paint colours, roughened by an SVG filter). Doodles are illustrations: a person, a button, a camera. Never a picture pretending to be a real screen. Add a doodle by adding a function to `DOODLES` in `assets/doodles.js`.
- **`soft`** (`"texture": "soft"`, used by `illustrated-explainer`): a clean vignette and no grain, for flat-vector pictures. `theme.outline` sets the characters' line width in px (`0` = no outlines; the preset uses 3 so a light mascot reads on light skies). Add a layered world by adding a function to `WORLD` in `assets/scenes.js` that returns `layers` (`[{depth, svg}]`, far to near) and `defs` for its gradients.
- **Own CSS** (`theme.css`: a string, or a list of lines): a look's own rules, applied after the built-in styles on every slide, for what the colour and font roles can't say: uppercase headlines, a solid highlight box, wider margins so screens are bigger, outlined windows with a hard shadow. Target the page's classes (`.h`, `.hl`, `.box`, `.scr`, `.points .point`, `#stage.dark`); a rule that must also beat an entrance animation needs `!important` (the highlight sweep animates `background-size`). Keep it to the look: layout logic stays in `slide.html`.

## Diagrams (`flow`)

A `flow` slide draws boxes and arrows from a short list, laid out by the renderer, in the look's colours (wobbly in the paint look). Use it where the voice explains **how things connect**: a process, a cause and effect, a loop, a concept and its parts. It replaces a `points` slide whenever the items lead into each other.

| `shape` | Draws | Good for |
| --- | --- | --- |
| `auto` (default) | columns ranked along the arrows: a chain, or branches that split and merge; `direction: "column"` runs it top to bottom; a link back up the list arcs over | a process, a pipeline, inputs → result |
| `cycle` | the nodes on a loop, each arrow to the next and the last back to the first | a feedback loop, a habit, an iteration |
| `hub` | the first node in the middle (highlighted), the others around it, spokes from it (`arrows: false` for plain connectors) | a concept and its parts, one cause, many effects |

```markdown
> SLIDE {"layout":"flow","title":"Picking a topic","nodes":["Your CSV","Search queries","Customer pains","Clusters",{"text":"Top 3","tone":"accent"}],"links":[["0","1"],["0","2"],["1","3"],["2","3"],["3","4","scored"]]}
```

- Nodes: 1–5 words each (the box fits its text from 52 px down to 30 px; the check fails on a box that still doesn't fit, overlapping boxes, or more than 7 nodes). A `sub` adds a small second line. `id`s are optional: links can use the index (`"0"`, `"1"`…).
- Links: `[from, to]` or `[from, to, "label"]` (a 1–2 word pill on the arrow; on a flat arrow it floats above it). `{"from","to","label","dashed":true}` for a maybe or a later step. Without `links`: a chain in list order (`cycle`: back to the start; `hub`: spokes).
- Highlight with `on: ["id"]` or `tone: "accent"`; `tone: "dark"` for the thing to avoid.
- **Build it step by step**: `"reveal": "build"` with exactly one spoken line per node adds one box per line (the newest highlighted, its arrows drawing in); the layout is fixed from the start, so nothing jumps.
- **Over a world**: `"bg": "aurora"` (any scene background) puts the diagram over the picture, with the title on a plate; with the camera on, the world drifts behind the still diagram.
- It's a drawing of an idea, not data: real numbers and real outputs still go on `number`, `table`, `doc` or `chat` slides.
