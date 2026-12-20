# Thumbnail layouts, gallery and preferred styles — detail

Open when choosing feed or template layouts, building the gallery round, or applying a channel's `thumbs.prefer` / `thumbs.avoid`. The main rules are in `thumbnail-playbook.md`.

## Feed layouts (styles common on the home page)

Four layouts copy how popular explainer thumbnails are built, drawn over a full-bleed picture: a `scene` (the same backgrounds, characters and props as the scene slides, in the video's look) or the `photo`. They borrow a structure, never a channel's logo, art or face.

| `layout`   | Looks like                                                                                                                       | Text                                                         |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| `question` | one huge outlined headline across the top (a claim; a question only on `curiosity`), the picture under it (geography explainers) | ≤ 3 words, Anton; `highlight` turns the word yellow          |
| `title`    | a documentary title: stacked condensed words on the left, a small `tag` under them                                               | 2–3 words, one per line (`\n`), Oswald; `tag` ≤ 24 chars     |
| `mood`     | one short condensed claim top-left over a moody picture (animated short films)                                                   | ≤ 3 words, Oswald                                            |
| `card`     | a white card next to the character (talking-head explainers)                                                                     | the claim in ≤ 5 words, `\n` per line; `highlight` = a block |

A lone character in the scene is drawn larger than on a slide (it's the subject). Without a `scene`, `question`, `title` and `mood` fall back to the robot (paint look) or the mascot at night, and `card` puts the photo, doodle or mascot on the right. The logo moves to a free corner. Anton and Oswald are bundled in `assets/fonts/` (SIL OFL 1.1).

```json
{
  "layout": "mood",
  "text": "It forgets you",
  "highlight": "forgets",
  "claim": "Past the context window the chat drops your first messages; shown in IDEA 2",
  "scene": { "bg": "space", "cast": ["robot:shrug"] }
}
```

## More layouts (drawn by the template, no picture needed)

Ten more layouts, each with its own ground, type and colours, for claims a big headline over a mascot doesn't carry well. The template draws them alone (the ghost, a doodle from `assets/doodles.js` or the `photo` is the visual), so they cost nothing and work without an OpenAI key, on a thumbnail and on a Short's cover. The channel logo is off unless `"logo": true`. The headline still states the claim (Say the claim in `thumbnail-playbook.md`), and every field below goes through the checks (exit 2 when something required is missing, overflows or leaves a cover's safe zone).

| `layout`    | Looks like                                                                                                         | Fields (besides `text`, `highlight`)                                                                                              | Words     | Fits the angle            |
| ----------- | ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------- | --------- | ------------------------- |
| `number`    | one huge yellow figure, the label under it, the ghost reacting on the right                                        | `number` ("90%", "3×", "20"; a trailing unit is drawn smaller, ≤ 4 characters reads best); `mascot` / `doodle` / `photo`          | ≤ 5 (7)   | `desire`, `proof`, `news` |
| `split`     | before / after: two diagonal halves (red ✕, green ✓), a label and a doodle on each, the headline across the bottom | `left` / `right`: `{ "label", "object", "mark" }` (`object` = a doodle name; `mark` defaults ✕ left, ✓ right, `null` = none)      | ≤ 4 (5)   | `desire`, `fear`          |
| `proof`     | the real chat, the phrase that proves it highlighted and circled in red, the verdict under it                      | `chat`: 1–2 bubbles `{ "role", "text" }`, **real text from the video**; `circle`: an exact substring of a bubble, ≤ 20 characters | ≤ 4 (5)   | `proof`, `fear`           |
| `redacted`  | a confidential paper with black bars, the claim stamped across it in red                                           | `doc`: `{ "title", "lines" }`; in `"IBAN: ES00…"` the value is never drawn, only a bar its length; a line without `:` is one bar  | ≤ 3 (4)   | `fear`, `curiosity`       |
| `news`      | a red "Última hora" / "Breaking" bar, the headline, the object glowing, a white ticker                             | `bar` (default by the video's language); `ticker`; `doodle` (default `warning`; `lock`, `bulb`…)                                  | ≤ 5 (6)   | `news`, `contrarian`      |
| `minimal`   | a quiet cream ground, one object next to the ghost, a sentence-case line, a small mono kicker                      | `kicker` (≤ 12 chars: "MCP", "PASO 1"); `doodle` (`plug`, `lock`, `book`…); `mascot`                                              | ≤ 5 (7)   | `explain`, `identity`     |
| `cinematic` | letterbox bars, the ghost dark with a cyan glow, stacked condensed words, a rule and a spaced tag                  | `tag` (≤ 32 chars); `mascot` / `doodle` / `photo`                                                                                 | ≤ 3 (4)   | `explain`, `curiosity`    |
| `meme`      | two stacked panels: the old way struck out with a grey ghost ✕, the new way with a happy ghost ✓                   | `panels`: exactly 2 `{ "text", "mark", "mascot" }`, ≤ 4 words each; no `text`                                                     | 4 a panel | `desire`, `contrarian`    |
| `tier`      | a ranked board: coloured labels, one value per row, the headline on the left                                       | `rows`: 2–4 `{ "label", "value", "color"? }`, best first                                                                          | ≤ 3 (4)   | `explain`, `identity`     |
| `notebook`  | lined paper, a marker title, up to 3 handwritten steps, a red note, the ghost taped on                             | `steps`: 1–3 lines of ≤ 5 words; `note` (≤ 18 chars: "sin programar")                                                             | ≤ 4 (5)   | `explain`, `desire`       |

Words: the aim, and the hard max in brackets. Honesty rules for these layouts:

- **`proof`**: the bubbles are what the video shows, word for word; never a chat written for the thumbnail.
- **`news`**: only for something that actually happened, recently. The headline says what is true (`RSA-2048 SIGUE EN PIE`), not the rumour.
- **`redacted`**: the hidden values are never drawn, but write placeholders anyway (`"DNI: 12345678Z"`), never real personal data.
- **`tier`** and **`number`**: rankings and figures come from the script or a source it cites, never rounded up.

```json
{
  "angle": "proof",
  "layout": "proof",
  "text": "El caso\nno existe",
  "highlight": "no existe",
  "chat": [
    { "role": "user", "text": "Dame un caso que respalde mi demanda" },
    {
      "role": "ai",
      "text": "Claro, mira este caso: Varghese v. China Southern (2019) establece que…"
    }
  ],
  "circle": "Varghese v. China",
  "claim": "ChatGPT invented a legal case that a lawyer then cited; shown in IDEA 1"
}
```

## Gallery round (more options first)

Before the A/B test, show the user the claim in **6–8 layouts at once**, so they pick from options instead of approving or rejecting two. Write `thumbs/gallery.json` (a Short: `cover/gallery.json`): one variant per layout, **named after the layout** (`"number"`, `"split"`…), with `"gallery": true`. Every variant keeps its `angle`, `claim` and `hypothesis` (one line: what this one bets on). Keep it free: template layouts and More layouts, plus the reaction look without an `image` (drawn from the vector library). A `generated` picture costs a call, so it joins later, as C at the A/B stage. Pick the layouts that fit the video's claims:

| The video's claim has…               | Put in the gallery               |
| ------------------------------------ | -------------------------------- |
| a number (a %, a count, a time)      | `number`, `bold`, `tier`         |
| a before and an after                | `split`, `meme`, `versus`        |
| a real chat or screen that proves it | `proof`, `chat`                  |
| a risk, a mistake, something private | `redacted`, `mood`, `bold`       |
| something that just happened         | `news`, `title`                  |
| a concept to explain                 | `minimal`, `cinematic`, `card`   |
| options to choose from               | `tier`, `versus`                 |
| steps or a recipe                    | `notebook`, `card`               |
| a joke that lands                    | `generated` (`look: "reaction"`) |

```bash
node ${CLAUDE_SKILL_DIR}/scripts/render-thumbnails.mjs $W/thumbs/gallery.json --gallery
```

It renders each variant into `thumbs/gallery/` and writes `thumbs/gallery/gallery.png`: every layout at 420 px (a cover at 240) and at 168 px, labelled with its name, layout and hypothesis. The user picks 2–3; copy those variants into `thumbs/spec.json` as A, B (and C), write the `hypothesis` from their angles, and go on with the normal review rounds.

## Preferred styles (`thumbs.prefer`, `thumbs.avoid`)

A channel learns which thumbnails its viewers click. `thumbs` in the video's `style.json` keeps that as a standing choice, so each video starts from it instead of the default pair. It comes from the config's `video.thumbs`, a profile, "same as last time" or the request (`--set thumbs.prefer=versus,generated --set thumbs.avoid=number`). `setup.mjs` checks the names and shows them in the settings summary.

```json
{ "thumbs": { "prefer": ["versus", "tier", "generated"], "avoid": ["number", "title"] } }
```

- **The names** are layouts (`bold`, `versus`, `chat`, `question`, `title`, `mood`, `card`, `generated` and the More layouts) or angles (`explain`, `desire`, `fear`…). `proof` and `news` are both: the layout with its own angle. An angle means a variant on that angle, in the layout that fits it best.
- **`prefer` is in order.** A and B are the first two preferred styles the video can fill honestly: a `versus` needs two real sides with the video's own numbers, a `tier` a real ranking, a `number` a figure the video proves, a `proof` a real chat. Skip the ones it can't, and say why. When fewer than two fit, pick the rest the usual way (the click-bait level's pair, Pick the angles first in `thumbnail-playbook.md`).
- **`generated`** in `prefer` keeps C a generated picture, with the usual set-up + punchline sentence (`thumbnail-generated-detail.md`; it still needs `generatedThumbs`, so an OpenAI key). In `avoid`, the long video gets no generated C.
- **`avoid`** keeps those layouts and angles out of the gallery, the pair and any fresh alternatives. Use one only when the user asks for it in a review round.
- **The gallery** shows every preferred layout that fits first, then the others.
- **Still one hypothesis.** Two preferred layouts on the same angle test the format (What makes the two variants a real test, in `thumbnail-playbook.md`); on different angles, they test the angle. Write it in `hypothesis` as usual.
- **Shorts covers** don't read it: their layouts and rules are their own (shorts playbook › Cover).

Example, `{"prefer": ["versus", "generated"], "avoid": ["number"]}` on a video comparing two tools: A is a `versus` with the video's real numbers on each side, B the strongest other claim in any layout but `number`, and C the generated picture with a set-up and a punchline.
