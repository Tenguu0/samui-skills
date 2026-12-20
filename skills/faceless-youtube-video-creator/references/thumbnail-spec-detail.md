# Thumbnail spec — detail

Open when writing `thumbs/spec.json` or `cover/spec.json` and you need a field, its layouts, or its limits. The main rules and a core example are in `thumbnail-playbook.md`.

## Spec

`thumbs/spec.json`:

```json
{
  "title": "Why ChatGPT can't count letters (and 4 fixes)",
  "hypothesis": "A bets on curiosity (an odd claim), B bets on proof (showing the failure)",
  "variants": {
    "A": {
      "angle": "curiosity",
      "layout": "bold",
      "text": "IT CAN'T\nCOUNT",
      "claim": "ChatGPT miscounts letters because it reads tokens, not letters; shown in IDEA 1",
      "highlight": "COUNT",
      "sticker": "4 fixes",
      "mascot": "shrug",
      "theme": "dark"
    },
    "B": {
      "angle": "proof",
      "layout": "chat",
      "text": "WRONG",
      "claim": "Asked for the r's in strawberry, it answers 2; the real chat in the HOOK",
      "chat": [
        { "role": "user", "text": "How many r's in strawberry?" },
        { "role": "ai", "text": "There are 2 r's.", "mark": "wrong" }
      ],
      "theme": "dark"
    }
  }
}
```

The compare sheet puts the channel's name under the title, as YouTube does: always the configured channel for the video's language (the config and `channel.md`), never one typed into the spec (a `"channel"` field is ignored with a warning).

| Field            | Layouts                      | Notes                                                                                                                                                                                                                                                      |
| ---------------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| `claim`          | all                          | the full sentence the headline asserts and where the video proves it (Say the claim in `thumbnail-playbook.md`); not rendered, checked by `claims.mjs`                                                                                                                                |
| `angle`          | all                          | the messaging angle (`explain` · `desire` · `fear` · `curiosity` · `proof` · `contrarian` · `identity` · `news` · `joke`); a note for the test, the renderer ignores it                                                                                    |
| `layout`         | all                          | `bold` · `versus` · `chat` · `question` · `title` · `mood` · `card` (feed layouts, `thumbnail-layouts-detail.md`) · `generated` (`thumbnail-generated-detail.md`) · `number` · `split` · `proof` · `redacted` · `news` · `minimal` · `cinematic` · `meme` · `tier` · `notebook` (More layouts) |
| `text`           | all                          | the headline; `\n` picks the break. Auto-sized from 168 px down to 84 px, then it's an overflow                                                                                                                                                            |
| `highlight`      | all                          | exact substring of `text` that gets the amber block                                                                                                                                                                                                        |
| `underline`      | all                          | exact substring of `text` underlined in the accent colour (one twist word; optional)                                                                                                                                                                       |
| `[name]` in text | all                          | the logo `logos/<name>.svg\|png` next to the spec, inline at cap height; only for a product the video is about (Rules in `thumbnail-playbook.md`)                                                                                                                                     |
| `image` | `generated` | `{ "prompt", "photo"?, "character"? ("mascot" or "hero.png"), "style"? }` (made by `gen-images.mjs --thumbs`) or `{ "src": "picture.png" }` (used as it is) |
| `objects`        | `generated`                  | `look: "reaction"` with no `image` only: 1–3 doodle names drawn as stickers around the ghost, the first one under the red arrow (reaction look, `thumbnail-generated-detail.md`)                                                                                                            |
| `look`           | `generated`                  | `reaction`: the loud reaction look for the picture and the headline (Reaction look); omit for the default look (`thumbnail-generated-detail.md`)                                                                                                                                             |
| `textSide`       | `generated`                  | `right` (default) · `left` · `top`: where the picture stays empty and the headline goes; always `top` on a Short's cover                                                                                                                                   |
| `sticker`        | all                          | small rotated amber tag, ≤ 14 chars ("4 fixes", "TESTED", "2026")                                                                                                                                                                                          |
| `theme`          | all                          | `dark` (default) or `light`                                                                                                                                                                                                                                |
| `logo`           | all                          | `false` hides the corner logo                                                                                                                                                                                                                              |
| `photo`          | `bold`, feed                 | path (relative to the spec) to the presenter cutout PNG; takes the right side                                                                                                                                                                              |
| `mascot`         | `bold`, `chat`, More layouts | `neutral` · `shrug` · `shock` · `wave` · `none` (default `neutral` when there's no photo)                                                                                                                                                                  |
| `doodle`         | `bold`, `chat`, More layouts | a Paint doodle instead of the ghost (any name from `assets/doodles.js`, e.g. `camera`, `button`); the paint look turns on by itself when the video's style has `texture: paint`                                                                            |
| `scene`          | feed layouts                 | `{ "bg": "night", "cast": ["robot:think"], "props": ["laptop"] }`, as on a `scene` slide (video playbook): backgrounds, `ghost` / `person` / `robot` in 9 poses, props                                                                                     |
| `tag`            | `title`, `cinematic`         | the small line under the title, ≤ 24 chars (≤ 32 on `cinematic`)                                                                                                                                                                                           |
| `left` / `right` | `versus`                     | `{ "label": "Before", "lines": ["…"], "mark": "wrong" }` / same with `"right"`; ≤ 3 short lines                                                                                                                                                            |
| `number`         | `number`                     | the figure, ≤ 4 characters reads best ("90%", "3×"); a trailing unit is drawn smaller                                                                                                                                                                      |
| `left` / `right` | `split`                      | `{ "label": "A mano", "object": "clock", "mark": "wrong" }`; `object` is a doodle name, `mark` defaults to ✕ left and ✓ right (`null` for none)                                                                                                            |
| `circle`         | `proof`                      | exact substring of one bubble, circled in red and highlighted; ≤ 20 characters (it never wraps)                                                                                                                                                            |
| `doc`            | `redacted`                   | `{ "title": "Contrato — confidencial", "lines": ["DNI: 12345678Z", "…"] }`: the value after `:` is drawn as a black bar; ≤ 6 lines                                                                                                                         |
| `bar` / `ticker` | `news`                       | the red label (default "Última hora" in Spanish, "Breaking" otherwise) / the white line along the bottom                                                                                                                                                   |
| `kicker`         | `minimal`                    | the small mono label over the headline ("MCP")                                                                                                                                                                                                             |
| `panels`         | `meme`                       | exactly 2 `{ "text": "Programar\n3 meses", "mark"?, "mascot"? }`: the first is the old way (struck out, grey ghost)                                                                                                                                        |
| `rows`           | `tier`                       | 2–4 `{ "label": "Difícil", "value": "Opus", "color"? }`, best first                                                                                                                                                                                        |
| `steps` / `note` | `notebook`                   | 1–3 handwritten steps of ≤ 5 words / a red note, ≤ 18 chars                                                                                                                                                                                                |
| `gallery`        | the spec                     | `true` (or `--gallery`): the gallery round, `gallery/gallery.png` instead of `compare.png` (gallery round, `thumbnail-layouts-detail.md`)                                                                                                                                                 |
| `chat` | `chat` | 1–3 bubbles `{ "role": "user" or "ai", "text": "…", "mark": "wrong" or "right"? }`, ≤ 70 chars each |

Exit code 2 = something overflows or the headline is over 5 words: shorten and re-run. Don't force a smaller font.
