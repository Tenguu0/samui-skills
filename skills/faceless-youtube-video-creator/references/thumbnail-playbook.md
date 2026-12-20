# Thumbnail playbook (two variants for A/B testing)

Every video ships with **two thumbnails, A and B**, for YouTube Studio's _Test & compare_ (it splits impressions between up to three thumbnails and picks the one with the most watch time), **plus a third, C, drawn by the OpenAI Image API whenever an OpenAI key is there** (`generatedThumbs`). Rendered locally by `scripts/render-thumbnails.mjs` from `thumbs/spec.json`.

Workflow: gallery round first (6–8 free layouts, user picks 2–3), then A/B (and C) review before delivery. Detail tables and field limits are in the detail files at the end.

## Say the claim (every headline)

A headline **states the video's claim** flat, as if already true for the viewer — not the topic, not a teaser, not a question. "IT ONLY PREDICTS WORDS", not "HOW LLMS THINK"; "IT FORGETS YOU", not "NO MEMORY?"; "3 PROMPTS, 2× BETTER", not "THIS CHANGES EVERYTHING". A claim the viewer can check beats a mystery they must decode at 168 px.

- **Shape**: subject + verb + the specific (a number, a named result, a negation): "IT CAN'T COUNT", "CHATGPT LIED TWICE", "FREE BEATS PAID". ≤ 4 words; cut the subject before the specific ("LIED TWICE"). The one exception is a `joke` sentence on a `generated` variant: longer, but its punchline is still the claim.
- **No hype words** (this, everything, secret, insane, crazy, you won't believe; esto, todo, secreto, increíble, brutal): they claim nothing.
- **No topic labels** from click-bait level 2 up (how / why / what / guide…; cómo / por qué / qué / guía…): the title names the topic, the thumbnail says what's true about it. At levels 0–1 a topic label is the point.
- **Questions only on a `curiosity` variant**, and only one the video answers with a claim you can write down.
- **Every claim is paid off.** Write it in full in the variant's `claim` field, with where the video proves it ("ChatGPT miscounts letters because it reads tokens, not letters; shown in IDEA 1 at 3:10"). If you can't write that sentence, change the headline, not the video. Numbers come from the script, never rounded up.
- `render-thumbnails.mjs` warns (`claims.mjs`) on a missing `claim`, a question outside `curiosity`, a topic label, a hype word and a bare noun ("TOKENS"). It reads the click-bait level from `style.json`: at 0–1 it doesn't warn on a topic label or a question, at 4–5 not on hype, and every variant still needs its `claim`. Fix warnings; keep one only when the user asks after hearing what it costs.

## Pick the angles first (wording + image strategy)

Before layouts, decide **why** someone would click. Each variant takes **one angle**, and A and B take **different angles**: that is the hypothesis. The angle sets both words and picture, so they say the same thing.

- `explain` — what is true about the thing, flat; the object itself, calm. Layouts `title`, `card`, `bold`.
- `desire` — the outcome as a fact, with its number; the after state, ✓, bright. `bold`, `versus`.
- `fear` — the mistake named as a verdict; the problem, ✕, darker scene. `mood`, `chat`, `bold`.
- `curiosity` — an odd claim that begs "why?"; one detail that doesn't fit, lots of space. `question`, `mood`, `card`.
- `proof` — the verdict of what the image shows; the real artifact from the video. `chat`, `versus`.
- `contrarian` — the opposite belief stated as fact; something crossed out or upside down. `bold`, `question`.
- `identity` — a claim about the viewer ("NO CODE NEEDED"); someone like them, or their tool. `card`, `bold`, `title`.
- `news` — what changed, as a fact; the new thing big, with a date/`sticker`. `bold`, `title`.
- `joke` — a known saying twisted into the claim, made literal as a picture. `generated`.

Read the promise in `brief.md` and write one claim per angle (9 lines) in the video's language and at the viewer level; pick the two strongest from different rows. **The default pair follows the click-bait level** (`"clickbait"`, script playbook › Titles): 0–1 `explain` vs `proof`; 2 `explain` vs `desire`, one with a number; 3 (default) a number the video proves vs a curiosity gap; 4–5 `curiosity` vs `fear` or `contrarian`, hype fine if the `claim` is paid off. With no honest number, use `curiosity` vs `desire`, `desire` vs `fear`, or `curiosity` vs `proof`. For viewer levels 0–2 keep words plain and concrete.

- **Words and image pull the same way.** Pose follows angle: `desire` → `cheer`/`wave`, `fear` → `shock`/`sad`, `curiosity` → `think`/`shrug`, `explain` → `neutral`/`point`, `joke` → `point`/`cheer`. The `mascot` field has `neutral` · `shrug` · `shock` · `wave`; a `scene` cast has all nine poses.
- **Don't over-promise**: `desire`/`fear` must be paid off in the video, `news` actually new, `proof` what really happens on screen.
- **Same title, different angle**: the title stays fixed in the test, so don't repeat its angle in the thumbnail.
- Write `"angle"` in each variant (the renderer ignores it) and the `hypothesis`: "A bets on desire (the better result), B bets on fear (the mistake to avoid)". Record the Test & compare winner with its angle in the topic sheet's `thumbnail_winner` (`A (desire)`), so the channel learns which angles work. A third variant C is a good place to try an untested angle.
- **Preferred styles come first** (`thumbs.prefer`, `thumbs.avoid` in `style.json`): they replace the level's default pair as long as the video can fill them honestly; the level still sets the words. Names are layouts or angles; `prefer` is in order, skip what can't be filled honestly and say why; `avoid` stays out of gallery, pair and alternatives, and is used only when the user asks in a review round. Shorts covers don't read it.

## Make the claim literal (visual metaphor)

The strongest thumbnails turn the claim into **one picture you get in a second**, often a joke: "the best place to hide a dead body is the second page of Google" with a skeleton in sunglasses leaning on the presenter, who points at a laptop showing bright Page 1 vs dark, cobwebbed Page 2.

- Draw the noun in the claim that can be drawn (a grave, a leak, a cage, a bin) in `scene` props or the prompt.
- A face (or the mascot) reacts and points at the proof; the gesture leads the eye there.
- Put the argument in miniature on a screen: a `versus` panel, a `chat`, or a laptop/phone showing before and after.
- Eye path face → words → proof: headline one side, subject the other, proof under the headline; never three things in a row.
- Warm subject, cool background (`dark` theme + warm character/prop); accent colour only on the punchline.
- One `highlight` on the punchline, at most one `underline` on the twist word.
- A searched-for product by its logo token only when the video is about that product.

Draft it with the angles: "what does this look like if literally true?" If it needs explaining, it's wrong. Template layouts get it through `scene`; `generated` draws it. The mascot can react and point in its own cartoon style instead of a face (a real face still tends to win, so test or use as stand-in); a ghost mascot also carries death/hiding/ignored jokes itself ("ghosted by ChatGPT").

## What makes the two variants a real test

A and B test **one hypothesis**, not two colour schemes; write it in `hypothesis` as "A bets on X, B bets on Y". The default test is two angles. Once the channel knows its winning angle, keep it on both and test the format instead: `bold` promise vs `chat` proof, face vs mascot with the same words, generated presenter vs mascot, `versus` contrast vs `bold` outcome, `question` result vs `mood` problem, `card` sentence vs `title` stacked words. Keep everything else equal (theme, sticker, logo) so the result means something.

## Gallery round, then review rounds

Before the A/B test, show the claim in **6–8 layouts at once** so the user picks from options instead of approving or rejecting two. Write `thumbs/gallery.json` (a Short: `cover/gallery.json`): one variant per layout, named after the layout, with `"gallery": true`, each keeping its `angle`, `claim` and one-line `hypothesis`. Keep it free — template and More layouts, plus the reaction look without an `image`; a `generated` picture costs a call and joins later as C. Match layouts to the claim: a number → `number`/`bold`/`tier`; before/after → `split`/`meme`/`versus`; a real chat → `proof`/`chat`; risk or private → `redacted`/`mood`/`bold`; just happened → `news`/`title`; a concept → `minimal`/`cinematic`/`card`; options → `tier`/`versus`; steps → `notebook`/`card`; a joke → `generated` reaction without an `image`. Preferred layouts that fit come first.

```bash
node ${CLAUDE_SKILL_DIR}/scripts/render-thumbnails.mjs $W/thumbs/gallery.json --gallery
```

It renders into `thumbs/gallery/` and writes `gallery.png` (each layout at 420 px, a cover at 240, and at 168 px, labelled with name, layout and hypothesis). The user picks 2–3; copy those into `thumbs/spec.json` as A, B (and C), write the `hypothesis` from their angles, and go on with review.

The user sees A and B before delivery and approves each or gives feedback (SKILL.md › §7). Turn feedback into one change per variant per round, leave an approved variant untouched so A/B still test one hypothesis, keep every round in `thumbs/rounds/r<n>/` and feedback in `thumbs/feedback.md`, and read past videos' logs before a new spec. The feedback-to-edit table is in the angles detail file.

## Layouts

Feed layouts draw over a full-bleed `scene` (the scene slides' backgrounds, characters and props, in the video's look) or the `photo`, borrowing a structure, never a channel's logo, art or face: `question` (one huge outlined headline across the top, ≤ 3 words, Anton), `title` (stacked condensed words left + small `tag`, Oswald), `mood` (one short condensed claim top-left over a moody picture, ≤ 3 words, Oswald), `card` (white card next to the character, claim in ≤ 5 words). A lone scene character is drawn larger; without a `scene` they fall back to the robot (paint look) or mascot at night, and `card` puts photo, doodle or mascot on the right.

Ten More layouts are drawn by the template alone — no picture or key needed, on a thumbnail and a Short's cover, logo off unless `"logo": true`: `number` (one huge figure + label), `split` (before/after diagonal halves), `proof` (the real chat, proving phrase circled), `redacted` (confidential paper, black bars, red stamp), `news` (breaking bar + ticker), `minimal` (cream ground, one object, kicker), `cinematic` (letterbox, cyan glow, stacked words), `meme` (old way struck out vs new way), `tier` (ranked board), `notebook` (lined paper, handwritten steps). Each has its own word limit and fields; checks exit 2 when something required is missing, overflows or leaves a cover's safe zone.

Honesty for these: `proof` bubbles are what the video shows, word for word; `news` only for something that actually happened recently, headline stating what is true, not the rumour; `redacted` values are never drawn — write placeholders, never real personal data; `tier`/`number` figures come from the script or a source it cites, never rounded up.

## Generated thumbnails and the reaction look

In the `generated` layout the OpenAI Image API makes the **picture** (presenter, metaphor, proof on a screen, one side left empty) and the renderer draws the **headline** in big outlined caps, so words stay spelled right, can change without paying for a new picture, and still go through every check.

- **When**: as variant C whenever an OpenAI key is found (`"generatedThumbs": true`, set by setup; one high-quality picture, counted in the settings estimate), on long videos and Short covers alike; A and B stay template layouts with their own hypothesis, C bets on a generated picture of the claim made literal. Also as B or C with the user's own picture (`image.src`, no key needed). Default C is a `joke`; with no joke that lands, C repeats the stronger of A's and B's claims over a generated picture.
- **Words**: a set-up + punchline sentence, up to 15 words (22 hard max); `\n` splits where you'd pause. `highlight` is the punchline, drawn bigger on a yellow brush stroke — the part that must read at 168 px; `underline` one twist word, optional. The `claim` is the punchline's fact.
- **Prompt** (`image.prompt`): only the scene — who, reaction and gesture, metaphor prop, proof on a screen. The renderer adds the polished photo + 3D-cartoon look, the empty text side, a calm bottom-right corner, no logos, no text but short quoted labels. `image.style` replaces the look.
- **Presenter**: `image.photo` is the reference for their likeness — only the presenter's own photo, with their OK, never another real person. Without it, no recognisable people: use a `character` or a robot.
- **Character**: `"character": "mascot"` sends `channel/mascot.png` as reference (else the `look.mascot` description); `"character": "hero.png"` does the same for any drawn character. Call it "the character" in the prompt. With no photo the whole picture is a cartoon in the character's style; with a photo too, both share the scene. Check the result for likeness. Without generation, put the same joke on a template layout (`scene` with `"cast": ["ghost:point"]` and props).
- **Logos are never generated**: write `[google]` in the text and put the file at `thumbs/logos/google.svg` (or `.png`); the skill ships no third-party logos, the user supplies them.
- **Make it**: `node scripts/gen-images.mjs $W --thumbs --dry-run` first (full prompts, free), then without `--dry-run` once the user OKs the cost (one high-quality picture per variant, `thumbs/gen/<hash>.png`; an unchanged prompt is never paid twice). Read each picture — text side empty, face and props read small, labels spelled right — then render as usual. The channel logo is off here; `"logo": true` puts it back.

`"look": "reaction"` is the loud reaction-channel look as a `generated` variant, a good C against the calm `dark` templates: headline slanted and heavier, punchline in yellow on a red brush stroke, 3–7 words stacked with a number or superlative carrying it, face close up on one side (~40%) with one exaggerated reaction, the topic as giant glossy cut-out objects with 1–2 red arrows, saturated red or electric blue glow. It is still a claim the video proves, never a tease, and never copies another channel's face, art, catchphrase or decorative brand logos. It fits `news`/`desire`/`fear`/`curiosity`, lists, comparisons and experiments at viewer levels 0–2; for level 4–5 or developer audiences keep it for C only. With no OpenAI key, leave `image` out and the template draws it free from vector art: red sunburst glow, the ghost big and reacting, 1–3 doodle `objects` as white-outlined stickers, a red arrow at the first.

## Rules (both variants)

- **Readable at 168×94** (the sidebar size). `compare.png` shows both at 640, 360 and 168 px wide: read it and drop anything unreadable at the smallest.
- **≤ 4 words of headline** (5 hard max), stated as a claim; the `generated` joke sentence and the More layouts' own limits are the exceptions. The thumbnail doesn't repeat the title, it adds to it: title "I tested 5 ways to stop ChatGPT making things up" → thumbnail "IT LIED. TWICE."
- One focal point. One highlight (amber block) on the tension word; at most one `underline` besides it.
- High contrast: `dark` theme (navy) by default; `light` (lilac) to stand out on a dark feed.
- **Keep the bottom-right corner empty**: YouTube puts the video length there. The renderer warns if text lands in it.
- Brand is light-touch: the logo tile sits top-left (`logo: false` to hide it; More and `generated` layouts default it off). No URL on the thumbnail.
- Faces: a real photo of the presenter outperforms a drawing, but there's none until the user sends one. Use a background-removed PNG cutout (`photo`); without it the ghost mascot stands in (`mascot`, or `image.character: "mascot"` on `generated`), and say so when delivering.
- Nothing misleading: `chat` and `proof` bubbles show text that happens in the video.
- **Another company's logo only when the video is about that product**, supplied by the user (`[name]` token, `thumbs/logos/`), kept small, suggesting no partnership. Never a logo as decoration.
- No real person's face other than the presenter.

## Vertical covers (Shorts)

The same renderer makes a Short's cover at 1080×1920 when the spec has `"format": "short"` (or the Short's `style.json` does, or `--vertical`): `cover-A.png`, `cover-B.png` (and `cover-C.png`) plus a `compare.png` on the Shorts shelf, in a 3:4 profile-grid crop and small. Layouts `bold`, `question`, `title`, `mood`, `card`, `generated` and the ten More layouts; text inside x 60–1020, y 240–1540 (exit 2 otherwise). No A/B test for Shorts: the user picks one, `--pick A` copies it to `cover.png`. A `generated` cover is tall (864×1536, saved under `cover/gen/`), headline always on top (`textSide` ignored), subject in the 45–80% height band, sentence aim ≤ 10 words (15 max). Cover rules: shorts playbook › Cover.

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

Core fields: `claim` (full sentence + where proved, not rendered, checked), `angle` (a note for the test), `layout` (`bold` · `versus` · `chat` · feed `question`/`title`/`mood`/`card` · `generated` · More `number`/`split`/`proof`/`redacted`/`news`/`minimal`/`cinematic`/`meme`/`tier`/`notebook`), `text` (`\n` picks the break, auto-sized 168→84 px then overflow), `highlight` and `underline` (exact substrings of `text`), `[name]` logo tokens, `sticker` (≤ 14 chars), `theme` (`dark` default or `light`), `logo`, `photo`, `mascot`, `doodle`, `scene`, and each layout's own fields. The compare sheet puts the configured channel's name under the title, never one typed into the spec (a `"channel"` field is ignored with a warning). Exit code 2 = something overflows or the headline is over 5 words: shorten and re-run, don't force a smaller font.

## Detail Files

- `references/thumbnail-angles-detail.md` — feedback-to-edit table, claim examples (EN/ES), full nine-angle and click-bait-pair tables, literal-metaphor and format-test breakdowns. Open with `muse.read` when drafting headlines, choosing angles or applying feedback.
- `references/thumbnail-layouts-detail.md` — feed/More layouts in full (fields, word limits, honesty rules, examples), gallery table, preferred styles. Open with `muse.read` when choosing layouts or building the gallery.
- `references/thumbnail-generated-detail.md` — `generated` and reaction look in full, vertical Short covers. Open with `muse.read` when making a generated variant or a Short cover.
- `references/thumbnail-spec-detail.md` — every spec field with its layouts and limits. Open with `muse.read` when writing a spec beyond the core fields above.
