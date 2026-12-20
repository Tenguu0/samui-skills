# Long-form script playbook (8–20 min)

How a script reads, and the format `scripts/script-stats.mjs` checks. Read [channel.md](channel.md) first for reminder/subscribe lines.

## Length budget

An AI voice reads at **its own rate** (checker reads `style.json`, `scripts/voices.mjs`): Kokoro ≈ **185 wpm** (default speed 0.92), OpenAI ≈ **170** (1.1), presenter ≈ 150 (`--wpm 150`). Pauses capped, no silence between slides — sections join with spoken bridges. Exception: a **beat** (≈ 0.6 s, 3× the normal pause) after lines that must land; renderer adds one after each section's last line, `> BEAT` asks for one (hook promise, wow lines, mid-hook tease; 1–2 per idea). End slide +20 s; demos add wordless time (`> DEMO (40s): …`).

Length chosen at the start (8–20 min, `minutes` in `$W/style.json`); checker fails > 1 min off. **Default 15 min, 4 ideas**; scale ideas, not hook/intro. At 8–9 min two ideas can carry it (mid hook after the first). No target: old 12–18 min window. Viewer level recommends length.

| Target | Spoken words (voice 185 wpm · presenter 150, before demos) | Ideas |
| --- | --- | --- |
| 8–9 min | ≈ 1,500–1,650 · 1,200–1,350 | 2–3 |
| 10–11 min | ≈ 1,850–2,000 · 1,500–1,650 | 3 |
| 12–13 min | ≈ 2,200–2,400 · 1,800–1,950 | 3–4 |
| 14–16 min | ≈ 2,600–2,950 · 2,100–2,400 | 4 |
| 17–18 min | ≈ 3,150–3,300 · 2,550–2,700 | 4–5 |
| 19–20 min | ≈ 3,500–3,700 · 2,850–3,000 | 5 |

## Viewer level (0–5)

Asked first (SKILL.md §1a), saved as `level` in `$W/style.json`: how technical the **viewer** is, not the topic; same scale any subject. One level all video; mixed audience gets the lower done well. Full table and developer audience: [script-audience-detail.md](script-audience-detail.md).

- **0** new — 8 min, 2 ideas; everyday words, ≤ 2 named terms each with a comparison; what it does, never how; no code.
- **1** tried it a few times — 8–10 min, 2–3; plain words, ≤ 4 terms, defined in a sentence + comparison first time.
- **2** does it regularly (usual how-to viewer) — 10–12 min, 3; common terms defined once.
- **3** enthusiast comparing approaches — 15 min, 4; terms free after a one-line first definition.
- **4** practitioner — 15–18 min, 4; jargon assumed, basics undefined; trade-offs, numbers, code/failure proof.
- **5** expert — 18–20 min, 4–5; precise terms, mechanisms/papers/models, edge cases, evidence limits; ≤ 1 comparison.

How it shapes the writing: **hook** — 0–2 an everyday moment lived, 4–5 a surprising fact or failure with a number. **Comparisons** — 0–2 every mechanism gets one from ordinary life, before the real term, the same one reused; at 4–5 the exception. **Terms** — 0–2 only terms the viewer will meet again, introduced once ("this memory limit has a name: the context window"), same word kept, never two new terms in one sentence; at 4–5 don't define what they know. **Depth** — lower wider and shallower, higher deeper on fewer claims; never pad a low-level video long (15 minutes probably means level 3). **Research** — 3–5 every number sourced (§2b); 0–2 facts checked, numbers on screen one per idea at most. **Packaging** at the same level (plain outcome 0–2, precise term with number 4–5); how hard it sells is the click-bait level, its own setting. **Developer audience** (`"audience": "developer"`, level 4 default): programming comparisons, software words never defined, real code/terminal proof per idea, paste-in-today ideas — detail file above.

`script-stats.mjs` reads `level` (or `--level`), counts the technical terms said out loud, and warns when a level 0–2 script exceeds the table (listing them, so each gets its definition and comparison), when a level 4–5 script uses almost none (probably too basic), and when `minutes` is far from the level's range. Its term list is about AI; for another field list the jargon in `style.json` (`"terms": ["mulch", "pH", "NPK"]`).

## Structure

Fixed order; times for 15 min, scale the ideas. [`video-ideas.example.csv`](video-ideas.example.csv) outlines 12 such videos.

| Section | Heading | Length | Job |
| --- | --- | --- | --- |
| **Hook** | `## [HOOK]` | 20–35 s | Earn the next 30 s: sentence 1 names the topic, next 1–2 the contrast (hook check). Open on the most surprising thing, config-allowed opening, shown; match title/thumbnail at once. No "hi guys", name or subscribe. |
| **Intro** | `## [INTRO]` | 40–75 s | Who it is for, what they walk away with (roadmap, best idea withheld), **channel reminder**, why trust you: what you tested. |
| **Idea 1** | `## [IDEA 1] <chapter title>` | 1½–4 min each | Strongest _easy_ idea first: an early win. |
| **Idea 2** | `## [IDEA 2] <chapter title>` | 1½–4 min | Second idea; the mid hook follows it. |
| **Mid hook** | `## [MID HOOK]` | 20–50 s | At 40–60%: one-line recap, **subscribe ask**, open a loop ("the next one is the one most people get wrong"). The re-hook where retention dips. |
| **Idea 3…5** | `## [IDEA 3] <chapter title>` | 1½–4 min each | Best idea in the second half: it is what the mid hook promised. |
| **Summary** | `## [SUMMARY]` | 45–120 s | Config form (below), default checklist one line per idea in order; then the one thing to do today. |
| **Outro** | `## [OUTRO]` | 15–40 s | **Channel reminder** + **subscribe ask** + next video. Stop when done; last 20 s carry the end screen. |

### Inside every idea

Each idea is a mini video, five beats; chapter title ≤ 40 chars, payoff not "Part 2":

1. **Claim** (1–2 sentences, tweetable). 2. **Why it works** in plain words, one analogy at most. 3. **Proof on screen** — real artifact/prompt/before-after/number (`table`/`doc`/`fields`/`chat`/`image` slide, or `> DEMO`); every idea, what people remember. 4. **The catch** — when it fails or a common mistake; the honesty/"Limitations" beat. 5. **Bridge** — one line looping into the next idea.

### Retention moves

- Pattern interrupt every 60–90 s (screen, B-roll, zoom, on-screen text, question), marked with cues. Open loops teased early and **all paid off**. Specific beats general ("a 40-page contract"). Say where we are ("that's two of four").
- **Something usable before 0:30** — one real thing (number, rule, result on screen) in hook or intro, best idea still later. Holding every payoff to the end loses people. Watch share still watching at 0:30 (rule of thumb ≥ 70%).
- **No coasting middle.** Viewers leave one at a time on a slow slope. Every post-mid-hook idea needs its own proof, catch and loop. Watch share at 50% (rule of thumb ≥ 35%, less past 30 min).

### Hook openings and summary form (config `script`)

Set in `faceless-youtube.config.json`, overridable per video in `style.json` (`"script": {…}`, merged key by key); use only listed openings, fitting the strongest true moment. Default `"hooks": ["result", "failure", "claim"], "summary": "checklist"`: `result` end result shown first, `failure` a recognised failure, `claim` a bold true claim proved. Also available: `expert` (named expert/team/lab does differently — source on screen and in `brief.md`, never "insiders say") and `old-way` (current habit named old, new way proved on a real task, where old still wins said). Summary: `checklist` ideas one line each in order; `questions` 2–3 questions for the viewer's own task (checker warns under 2); `auto` — questions for one recurring decision, checklist for separate tips. Both end on today's one action. Add an opening only when a trend scan shows it in 3+ viral videos from 2+ channels.

### The hook check

A hook lets the viewer decide to stay: **topic clarity** + **on-target curiosity**. It judges every hook the skill writes (long, Short, trend, channel review): first 2–3 spoken sentences **alone** with the first slide's words, as if title/thumbnail unseen, in this order. `hook.mjs show <$W>` prints them so; verdicts in `brief.md` (SKILL.md §4). Examples: [script-examples.md](script-examples.md).

1. **Delay** — sentence 1 names the topic in ≈ 15 words (5 s)? Cut warm-ups ("Picture this"); move the topic line to the top. **Withhold the answer, never the topic.**
2. **Confusion** — one reading only, words this level knows; plainest words in the video, subject first, active voice, no unexplained term.
3. **Irrelevance** — "you" by sentence 2, a pain they have; "you/your" before "I/we", your test next as proof; a need, not nice-to-know.
4. **Disinterest** — gap between what they believe/do now (A) and what the video shows (B), in sentences 2–3, stated or implied; B faster/cheaper/better, or A broken where trusted.

Sentence 1 topic+pain, 2–3 contrast, rest shows it and promises; one line doing both is strongest ("Temperature zero isn't deterministic."). No face carries a vague line, so slide 1 shows topic/contrast in words (muted previews), never mood only. Every opening passes the same four (`expert` names expert+topic in sentence 1); mystery is the answer, not the topic. A first-person test may lead a Short's title; spoken hook still brings viewer in by sentence 2.

Checker warns on word-visible signals (warm-up, sentence 1 > 15 words, wordless first picture, no "you" in first two sentences, passive with agent); topic/contrast are the human read.

## Facts, demos and honesty

- **Never invent a model output, screen or number.** Real artifacts only; illustrative labelled. Presenter: `> DEMO (Ns): record live — expected: …`, record what really happens. Unbacked claims stay out or are flagged for the user.
- **Date-sensitive facts** (models, context sizes, prices, availability) checked by web search; each claim + source in `brief.md` under "Facts to verify before recording".
- No customer names/emails/real conversations on screen or in voice; blur/rewrite, label invented examples. Compare tools, don't bash: show failure, say what it means.

## Voice

First person, second person to viewer ("you" first in hook). Short one-breath sentences, one idea each; split if it needs two comma-breaths. For TTS/ear: contractions, numbers/symbols as said ("a hundred and twenty-eight", "Account, then Team"), no `→`/`/`/parentheses/"as shown above" in spoken lines, quotes after a comma. Avoid "In today's video", "without further ado", "let's dive in", "game-changer", "unlock", "leverage", "revolutionize", "in the world of AI", "buckle up", "smash that like button". Spanish if asked: neutral, tú, product names untranslated.

## Emotion and delivery

A voice reading every line the same way loses the viewer by minute two. Every script gets an emotional arc, written into the words first, then marked with `> TONE <name>`.

Arc: hook "wait, what?" (`intrigue`→`suspense`→`surprise`), intro trust (`warm`, plain), each idea curiosity→reveal→catch (`intrigue`, `surprise`/`excited`, `serious`), mid hook relief then pull (`warm`, `intrigue`/`suspense`), summary confidence (plain, one `excited`), outro goodbye (`warm`).

Write it into the words first (tone only helps a line that already has it): question before answer; withhold then reveal, payoff alone as a short line; stakes (cost of getting it wrong); cadence (long/short, claim/small proving detail — contrast is the hook-check gap); specific surprises (number on its own line: "Forty pages. It read three."); loops promised and paid; talk to them and name the feeling; `?` lifts, ellipsis pauses in `suspense`, ≤ 1 `!` per section; no fake hype ("mind-blowing" banned — a surprising true number does it).

Mark it: `> TONE <name>` on its own line right before the spoken line it applies to (one line only; the next returns to plain).

| Tone | For |
| --- | --- |
| `intrigue` | question/mystery; hook opener, bridge, mid-hook tease |
| `suspense` | build-up before a reveal |
| `surprise` | the reveal, wow line, surprising number |
| `excited` | a payoff that works, a win for today |
| `serious` | the catch, warning, cost |
| `warm` | reminders, subscribe ask, reassurance, goodbye |
| `playful` | light joke, absurd example |

Renderer timing per tone and how each voice acts it: [script-examples.md](script-examples.md). Worked example there too. `"expressive"` in `style.json` scales the timing (0 off, 1 default, 1.5 more dramatic).

**How many:** about 10–30% of lines — hook two or three, each idea one `surprise` (on the `> BEAT` line) and usually one `serious` (the catch), mid hook one tease. A `suspense` line must pay off (`surprise` or `excited` in the same or next section). The checker warns on a flat read (no tones, fewer than three kinds) and over-acting (over 40% of lines).

## Story-telling (the `story` look)

When `style.json` has `"style": "story"`, the same seven sections, markers and timing carry a story instead of a list: cold open on a moment that names the problem, each idea a small story (situation, what broke, the turn, the lesson, a bridge question), summary replaying the opening scene with the lessons applied. Proof stays real; a composite scene says so. Full rules: [script-story-modes.md](script-story-modes.md).

## Writing for Story teller (`"mode": "storyteller"`)

One picture per sentence, so sentences must be picturable: one per line, 6–20 words, one thread of people and places, storyboard framing, prompts in English. Numbers and documents still prove on `number`/`table`/`doc`/`chat` slides — a picture illustrates, never proves. Full rules: [script-story-modes.md](script-story-modes.md).

## `script.md` format (what the checker reads)

```markdown
# <working title>

## [HOOK]

> VISUAL: cold open on the screen recording, the model confidently counting 2 r's in "strawberry"

This model can write a legal contract. It can't count the letters in "strawberry".

## [INTRO]

> CHANNEL

On this channel I test what AI can actually do…

## [IDEA 1] Why it can't count letters

…spoken text…

> DEMO (40s): record live — ask for the r's in "strawberry", then ask it to spell it with dashes first. Expected: second one is right.

## [MID HOOK]

> SUBSCRIBE

…

## [IDEA 3] The hack that fixes long documents

…

## [SUMMARY]

…

## [OUTRO]

> CHANNEL
> SUBSCRIBE
> END SCREEN: next video "…" + subscribe button

…
```

- `## [TAG]` headings in that order; idea headings add the chapter title. Everything not starting `>` is spoken and counted.
- `>` cues are never spoken: `SLIDE {…}` (video-playbook.md), `VISUAL:`, `SCREEN:`, `B-ROLL:`, `ON-SCREEN TEXT:`, `DEMO (Ns):`, `END SCREEN:`, markers `CHANNEL`, `SUBSCRIBE`, `COMMENT` (before the spoken question), `BEAT` (≈ 0.6 s after line above), `TONE <name>` (line below). `DEMO`/`PAUSE (Ns)`, `BEAT` and `TONE` add their time to the estimate; checker warns on an idea with no `BEAT` and on emotion rules.
- Required: `CHANNEL` in INTRO+OUTRO, `SUBSCRIBE` in MID HOOK+OUTRO; `SUBSCRIBE` in HOOK/INTRO fails.
- Karaoke (`"captions": "karaoke"`): `**word**` boxes it (1–2 per section); voice ignores marks. Pace 6: a cue may fall mid-sentence — no full stop, carry on next slide, voiced as one sentence (video playbook › Pace).

## Title and description (`youtube.md`)

3 title options (≤ 60 chars, ≤ 100 hard; Titles below), description whose first 2 lines restate the promise with the CSV's main search phrase and name who it is for (YouTube sorts by topic and viewer before showing it), then what's inside, chapters (from `chapters.txt`, first `0:00`, ≥ 3, each ≥ 10 s, **re-timed from the final edit**), links mentioned, channel.md footer; 5–10 tags from the CSV; pinned comment drafted three ways for the user to pick. Full rules: [script-packaging-detail.md](script-packaging-detail.md).

## Titles

How hard a title sells is the **click-bait level** (`"clickbait"` in `style.json`, 0–5, default 3; asked in the settings summary, SKILL.md §1a). It sets titles, thumbnail words, a Short's title and cover, and a TikTok caption's first line. At any level the video pays off the promise: higher teases harder, never lies.

Levels: **0 Informational** topic plainly, no hype/`!` ("What is prompt caching?"); **1 Descriptive** topic + what it does, flat; **2 Benefit-led** payoff first, honest number, topic named, never a bare label; **3 Curious (default)** one number option, one curiosity gap, no topic labels ("The one setting that halves your prompt bill"); **4 Bold** every option gap/stakes, capitals on one stake word; **5 Clickbait** subject may be withheld, emotional words, one `!`, every option a gap. Full table with examples: [script-titles-detail.md](script-titles-detail.md).

At **level 3** (2 and 4–5 same spirit, softer/harder): lead with what the viewer gets or avoids in their words, topic term second or in the description; at least one option with a real number the video proves; at least one with a curiosity gap the first 30 s start closing and the thumbnail doesn't give away; never a topic label from level 2 ("X explained", "What is X?"); specific (tool, number, recognised situation) beats clever adjectives. Levels 0–1: topic leads plainly, no withheld subject. Level 5 may withhold the subject, so the hook's first sentence names it. Full rules, December 2026 formulas, stranger test, saturation check: [script-titles-detail.md](script-titles-detail.md).

**With the title model** (`"titles": "model"`, [title-model playbook](title-model-playbook.md)) the niche's numbers come before these formulas: 8–10 candidates at the same level, winning features/pairs only when true, losing features avoided even if rules suggest them (December 2026 AI scan: numbers barely mattered, no capitals ≈ 0.56× channel), ranked by `title-model.mjs rank`; unmeasured features keep these rules. `youtube-meta.mjs` warns by level (0–1 hype/`!`; from 2 topic-only; at 3 no number or gap among title + `titleOptions`; 4–5 chosen title with neither). Spanish same levels; same rules for a Short's title (shorts playbook › Packaging) and thumbnail words (thumbnail playbook › How to use it).

## Comment ask (`"commentAsk": "on"`)

One spoken question, once, viewers can answer from their own experience in one line — never "what do you think?". `> COMMENT` right before it, at the end of its idea (after proof, before bridge), not in hook/intro/outro or with a subscribe ask; on screen as an `over` card at its first word; the pinned comment repeats it. In a Short: last `[PAYOFF]` line before the loop, ≤ 10 words, on screen, repeated in pinned/TikTok/Reels captions. Checker warnings and card JSON: [script-packaging-detail.md](script-packaging-detail.md).

## Pinned comment

First thing under the video; **one job, one ask** — `question` (own experience, safe default), `resource` (the used prompt/template/repo by real link), `next` (published continuation), or `vote` (named options). Never subscribe or likes. Draft one per fitting type, propose the best three (SKILL.md §6). Line 1 carries the point; specific to this video; one real link at most, never invented; answerable in one line; ≤ 300 chars, narrator's voice; Shorts get `question`/`vote` only (comment links aren't clickable). Full rules and examples: [script-packaging-detail.md](script-packaging-detail.md).

## Detail Files

- [script-audience-detail.md](script-audience-detail.md) — the full viewer-level table (words, explaining, proof, pictures per level) and the developer (solo/indie) audience in full. Open with `muse.read` when choosing a level or writing for developers.
- [script-story-modes.md](script-story-modes.md) — the `story` look and Story teller writing rules in full. Open only when `style.json` sets `"style": "story"` or `"mode": "storyteller"`.
- [script-titles-detail.md](script-titles-detail.md) — click-bait levels and level-3 rules in full, December 2026 formulas, stranger test, saturation check, topic-label rewrites. Open when writing title options.
- [script-packaging-detail.md](script-packaging-detail.md) — `youtube.md` in full, comment-ask placement/card/checker, pinned-comment types and rules. Open at packaging time.
- [script-examples.md](script-examples.md) — hook weak/better examples, emotional arc and tone timing/rendering, worked emotion marking. Open when a hook fails its check.
