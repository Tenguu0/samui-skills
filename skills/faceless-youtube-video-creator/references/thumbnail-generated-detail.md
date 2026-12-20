# Generated thumbnails, reaction look and Short covers — detail

Open when making a `generated` variant, using `"look": "reaction"`, or rendering a Short's vertical cover. The main rules are in `thumbnail-playbook.md`.

## Generated thumbnails (`generated` layout)

The dead-body example from Make the claim literal as a layout: the OpenAI Image API makes the **picture** (presenter, metaphor, proof on a screen, with one side left empty), and the renderer draws the **headline** on it in big outlined caps, so the words stay spelled right, can change without paying for a new picture, and still go through every check.

- **When**: **as variant C whenever an OpenAI key is found** (`style.json` `"generatedThumbs": true`, set by setup; one high-quality picture, counted in the settings summary's estimate), on long videos and Short covers alike; A and B stay template layouts and keep their own hypothesis, C adds "C bets on a generated picture of the claim made literal". Also as B or C when the user has a picture of their own (`image.src`, e.g. made in ChatGPT; no key needed). Default C is a `joke`; with no joke that lands, C repeats the stronger of A's and B's claims over a generated picture, which tests the picture against the template.
- **The words**: a set-up + punchline sentence, up to 15 words (22 hard max; the example has 20 and only works because the highlight carries it). `\n` splits it where you'd pause; each line is balanced on its own. `highlight` = the punchline (drawn a size bigger on a yellow brush stroke: the part that must read at 168 px); `underline` = one twist word, optional. The `claim` is the punchline's fact, and the video proves it.
- **The picture prompt** (`image.prompt`): only what's in the scene: who, their reaction and gesture, the metaphor prop, the proof on a screen. The renderer adds the rest (thumb-image.mjs): the polished photo + 3D-cartoon look, the empty text side, a calm bottom-right corner, no logos, no text but short quoted labels ("Page 2"). `image.style` replaces the look with your own words (e.g. the video's illustration style).
- **The presenter**: `image.photo` (a clear, front-lit photo of the presenter) is sent as the reference, so the picture shows their likeness. Only the presenter's own photo, with their OK; never another real person. Without it the prompt asks for no recognisable people: use a `character` (next) or a robot instead.
- **A character** instead of the presenter, or next to them: `"character": "mascot"` puts your channel's mascot in: `channel/mascot.png` (your own artwork of it) is sent as the reference picture, so it looks like yours; without that file, the `look.mascot` description is used. `"character": "hero.png"` does the same for any drawn character from a picture of it (relative to the spec; a drawing, never a real person). Call it "the character" in `image.prompt`. With no `photo`, the whole picture is drawn as a cartoon in the character's own style (`CHARACTER_STYLE` in thumb-image.mjs), so it doesn't look pasted onto a photo; with a `photo` too, both share the scene (the presenter's photo goes first, the character second). Read the result for likeness: same shape, colours and face as the reference. Without generation, the same joke goes on a template layout: `scene` with `"cast": ["ghost:point"]` and the props.
- **Logos** are never generated (the model misdraws them): write `[google]` in the text and put the file at `thumbs/logos/google.svg` (or `.png`). The skill ships no third-party logos; the user supplies them.
- **Make it**: `node scripts/gen-images.mjs $W --thumbs --dry-run` (the full prompts, free), then without `--dry-run` once the user OKs the cost (one high-quality picture per variant, saved as `thumbs/gen/<hash>.png`; an unchanged prompt is never paid twice). Read each picture: the text side is empty, the face and props read small, labels are spelled right. Then `render-thumbnails.mjs` as usual.
- The channel logo is off on this layout (the picture is the whole frame); `"logo": true` puts it back.

```json
{
  "angle": "joke",
  "layout": "generated",
  "text": "The best place to hide a dead body\n(and never get cited by AI)\nis the second page of [google]",
  "highlight": "hide a dead body",
  "underline": "never",
  "claim": "Pages past Google's page 1 are almost never cited by AI answers; shown in IDEA 2 at 6:40",
  "textSide": "right",
  "image": {
    "prompt": "The presenter, delighted, pointing at an open laptop; a skeleton in black sunglasses leans on their shoulder, laughing. The laptop shows two search result pages: \"Page 1\" bright, with three cute round robot mascots holding magnifying glasses; \"Page 2\" dark and dusty, with a cobweb, a small skull and a bone.",
    "photo": "me.png"
  }
}
```

The same variant with the mascot in place of the presenter: only the picture changes.

```json
"image": {
  "prompt": "The character, delighted, pointing with one arm at an open laptop on the left; a skeleton in black sunglasses leans an elbow on the character's head, laughing. The laptop shows two search result pages side by side: \"Page 1\" bright, with three cute round robot mascots holding magnifying glasses; \"Page 2\" dark and dusty, with a cobweb, a small skull and a bone.",
  "character": "mascot"
}
```

## Reaction look (`"look": "reaction"`)

The loud look of Spanish-language reaction and curiosity channels (the "25 COSAS QUE NO SABÍAS" family): it wins on a busy, young, mobile home feed, and it's the opposite of our calm `dark` templates, so it's a good C to test against them. It's a `generated` variant with `"look": "reaction"`: the picture gets the look's prompt (thumb-image.mjs › `REACTION_STYLE`, or `REACTION_CHARACTER_STYLE` with a character and no photo), and the headline is drawn slanted, heavier, with the punchline in yellow letters on a red brush stroke. We borrow the structure, never a channel's face, art or wording.

| What                 | How it's built                                                                                                                                                                                                            | In our spec                                                                                                      |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Wording**          | 3–7 words, ALL CAPS, stacked in 2–4 lines of different sizes: a **number** or a **superlative** carries it ("25", "1.000.000.000", "MÁS RICAS", "MÁS TACAÑAS"), the rest is the small set-up and tail ("…DEL MUNDO")      | `text` with `\n` per line; `highlight` = the number or superlative (drawn biggest, yellow on red)                |
| **Still a claim**    | the reference teases ("¿QUÉ PASARÁ…?", "25 COSAS QUE NO SABÍAS"); we keep the number and the superlative but make it a fact the video proves                                                                              | "LA IA FALLA 3 DE 10", "LA MÁS BARATA GANA", "25 ERRORES QUE PAGAS"; a question only on `curiosity`, as anywhere |
| **Format**           | face on one side (~40%, usually right), headline on the other, the topic object behind or under the headline; the text block tilts up a few degrees                                                                       | `textSide: "left"` (the face goes right); on a cover the headline is on top and the face under it                |
| **Face**             | the presenter close up, one exaggerated reaction: hand on the cheek + O mouth (shock), hand on the chin (thinking), jaw dropped; the same cap or glasses in every video, as a brand                                       | `image.photo` (their photo, with their OK); else `"character": "mascot"` (the ghost does the same faces)         |
| **Imagery**          | the topic as giant, glossy, hyper-real objects (a giant tomato, combat rations, a pile of coins, a black hole), cut out with a white sticker outline; 1–2 thick red curved arrows at the key one; a big "?" for a mystery | name the objects and the arrow's target in `image.prompt`; at most 4 objects, or nothing reads                   |
| **Colour and light** | saturated red (or electric blue) with a radial glow behind the subject and a dark vignette; HDR, punchy, everything looks composited                                                                                      | the look's prompt does it; `dark`/`light` themes don't apply                                                     |
| **Extras**           | an emoji (🤯), "???", a verified-badge-style name tag, a diagonal red slash between two scenes                                                                                                                            | at most one extra; drawn by the model only as part of the scene (no text but short quoted labels)                |

- **What we don't copy**: real people's faces other than the presenter (the reference puts billionaires and celebrities in; we draw them as generic figures or leave them out), another channel's catchphrase as the headline, and brand logos as decoration (Rules in `thumbnail-playbook.md`).
- **Where it fits**: `news`, `desire`, `fear` and `curiosity` angles, lists ("N things…"), comparisons and experiments ("I tested…"); viewer level 0–2. For a level 4–5 or developer audience, keep it for C only: it can read as clickbait to them.
- **On a Short's cover** it works the same, tall: headline on top, the reacting face and the giant object under it.
- **No OpenAI key? Leave `image` out.** The template then draws the look from the skill's own vector art, free: the red sunburst glow, the ghost big and reacting (`mascot`: `shock` by default, `shrug`, `wave`, `neutral`), 1–3 `objects` (doodle names from `assets/doodles.js`: `camera`, `warning`, `question`, `checklist`, `browser`, `trash`, `sheet`, `book`, `clock`, `magnifier`…) as white-outlined stickers, and a red arrow at the first object. It's flatter than a generated picture, but never an empty background; a generated C still beats it when the key is there.

```json
{
  "angle": "curiosity",
  "layout": "generated",
  "look": "reaction",
  "text": "LA IA FALLA\n3 DE 10\nPREGUNTAS",
  "highlight": "3 DE 10",
  "claim": "In our test ChatGPT got 3 of 10 everyday questions wrong; shown in IDEA 1 at 2:10",
  "textSide": "left",
  "image": {
    "prompt": "On the right, the character with both hands on its cheeks and an O-shaped mouth, shocked. On the left behind the headline area, low and small: a giant glossy phone showing a chat with a red cross, and a big red question mark; one thick red curved arrow points at the phone.",
    "character": "mascot"
  }
}
```

## Vertical covers (Shorts)

The same renderer makes a Short's cover at 1080×1920 when the spec has `"format": "short"` (or the Short's `style.json` does, or `--vertical`): `cover-A.png`, `cover-B.png` (and `cover-C.png`) and a `compare.png` that shows each on the Shorts shelf, in a 3:4 profile-grid crop and small. Layouts `bold`, `question`, `title`, `mood`, `card`, `generated` and the ten More layouts (each has its own cover arrangement: text in the top part, the visual under it); text inside x 60–1020, y 240–1540 (exit 2 otherwise). There's no A/B test for Shorts, so the user picks one: `--pick A` copies it to `cover.png`.

A **`generated` cover** (variant C with an OpenAI key) works as on a thumbnail, with three differences: the picture is tall (864×1536, `gen-images.mjs <the Short's folder> --thumbs` reads `cover/spec.json` and saves `cover/gen/<hash>.png`), the headline always goes on top (`textSide` is ignored) with the subject in the band from 45% to 80% of the height, and the sentence is shorter (aim ≤ 10 words, 15 max): it's read on a phone shelf and a profile grid. Rules for the cover: shorts playbook › Cover.
