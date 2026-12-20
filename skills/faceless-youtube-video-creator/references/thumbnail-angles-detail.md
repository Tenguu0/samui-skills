# Thumbnail angles, claims and review — detail

Open when drafting headlines, choosing the A/B angles, making a visual metaphor, or turning user feedback into spec edits. The main rules are in `thumbnail-playbook.md`.

## Review rounds (polishing with the user)

The user sees A and B before delivery and approves each one or gives feedback on it (SKILL.md › §7 › Review with the user). To turn feedback into spec edits:

| They say…                           | Try                                                                                                                           |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| "doesn't pop" / "too flat"          | `light` theme against the dark feed, highlight on a shorter word, a bigger character (fewer props)                            |
| "too busy" / "too much"             | drop the `sticker`, cut props or cast to one, fewer headline words                                                            |
| "I don't get it" / "unclear"        | say the claim plainly (`explain` angle: what is true about the thing), or a picture that shows it                             |
| "boring" / "generic"                | a sharper angle (`fear`, `contrarian`, `curiosity`) or the `proof` layout with the real artifact                              |
| "too clickbait"                     | `explain` or `proof`; the headline only promises what the video delivers                                                      |
| "the words are wrong"               | redraft 3 headlines from the same angle, pick the strongest; keep the highlight on the tension word                           |
| "too soft" / "not direct"           | turn it into a flat statement of the claim: subject + verb + the number or result, no question mark                           |
| "funnier" / "forgettable"           | the `joke` angle on a `generated` variant: the claim made literal as a picture (Make the claim literal)                       |
| "no face" / "use the mascot"        | `"character": "mascot"` on a `generated` variant: the mascot reacts and points instead of the presenter                       |
| "louder" / "like reaction channels" | `"look": "reaction"` on a `generated` variant (Reaction look): close-up reaction, giant cut-out objects, red arrows, red glow |

- Change one thing per variant per round when you can, so it's clear what made it better.
- Leave an approved variant as it is. Change only the one under review, so A and B still test one hypothesis.
- Every round is kept in `thumbs/rounds/r<n>/`. Every round's feedback goes in `thumbs/feedback.md`. Read past videos' logs before a new spec.

## Say the claim (every headline)

A thumbnail headline **states the video's claim**: the one thing it proves, said flat, as if it were already true for the viewer. Not the topic, not a teaser, not a question. A claim the viewer can check beats a mystery they have to decode at 168 px.

| Not this (label / tease / question) | This (direct claim)      | Why                                            |
| ----------------------------------- | ------------------------ | ---------------------------------------------- |
| HOW LLMS THINK                      | IT ONLY PREDICTS WORDS   | says what is true, not what the video covers   |
| NO MEMORY?                          | IT FORGETS YOU           | gives the answer; the title can ask            |
| THIS CHANGES EVERYTHING             | 3 PROMPTS, 2× BETTER     | a number the video shows                       |
| STOP DOING THIS                     | LONG PROMPTS FAIL        | names the mistake                              |
| PROMPT SECRETS                      | ONE LINE FIXES IT        | a result, not a hype word                      |
| ¿POR QUÉ OLVIDA?                    | OLVIDA A LOS 20 MENSAJES | the same in Spanish: the fact, with its number |

- **Shape**: subject + verb + the specific (a number, a named result, a negation): "IT CAN'T COUNT", "CHATGPT LIED TWICE", "FREE BEATS PAID". ≤ 4 words still holds: cut the subject before the specific ("LIED TWICE"). The one exception is a `joke` sentence on a `generated` variant (`thumbnail-generated-detail.md`): longer, but its punchline is still the claim.
- **No hype words** (this, everything, secret, insane, crazy, you won't believe; esto, todo, secreto, increíble, brutal): they claim nothing.
- **No topic labels** from click-bait level 2 up (how / why / what / guide…; cómo / por qué / qué / guía…): the title names the topic; the thumbnail says what's true about it. At levels 0–1 a topic label is the point.
- **Questions only on a `curiosity` variant**, and only one the video answers with a claim you can write down.
- **Every claim is paid off.** Write it in full in the variant's `claim` field, with where the video proves it ("ChatGPT miscounts letters because it reads tokens, not letters; shown in IDEA 1 at 3:10"). If you can't write that sentence, the headline over-promises: change the headline, not the video. Numbers come from the script, never rounded up.
- `render-thumbnails.mjs` warns (`claims.mjs`) on a missing `claim`, a question outside `curiosity`, a topic label, a hype word and a bare noun ("TOKENS"). Fix them like any warning; keep one only when the user asks for it after hearing what it costs.

## Pick the angles first (wording + image strategy)

Before choosing layouts, decide **why** someone would click. Every angle is still a direct claim (above): the angle decides which claim, not whether to make one. Each variant takes **one angle** from the list below, and A and B take **different angles**: that's the hypothesis. The angle sets both the words and the picture, so they say the same thing.

| `angle`      | The viewer thinks…                   | Wording formula                                                                                                               | Image                                                                                                             | Layouts that fit             |
| ------------ | ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| `explain`    | "That's exactly what I want to know" | What is true about the thing, flat ("IT ONLY PREDICTS WORDS", "IT READS TOKENS")                                              | The object itself, clear and calm: the diagram, the tool, the screen; neutral face/mascot                         | `title`, `card`, `bold`      |
| `desire`     | "I want that result"                 | The outcome as a fact, with its number ("10× BETTER ANSWERS", "WRITES IN 30 S")                                               | The after state: a happy/relieved character, a ✓, bright `light` theme, warm scene                                | `bold`, `versus` (after big) |
| `fear`       | "Am I making this mistake?"          | The mistake named, as a verdict ("LONG PROMPTS FAIL", "IT LIED TO YOU")                                                       | The problem: a ✕, a wrong answer, a shocked character, darker `dark`/`mood` scene                                 | `mood`, `chat`, `bold`       |
| `curiosity`  | "Wait, why?"                         | An odd claim that begs "why?" ("IT CAN'T COUNT", "IT SEES 2 R'S"); rarely a question                                          | One odd detail that doesn't fit: a puzzled character, a strange object, lots of space                             | `question`, `mood`, `card`   |
| `proof`      | "I can see it working (or failing)"  | The verdict of what the image shows ("IT FAILED", "WRONG 3 TIMES")                                                            | The real artifact from the video: the chat, the before/after, the number on screen                                | `chat`, `versus`             |
| `contrarian` | "That's not what I thought"          | The opposite belief, stated as fact ("PROMPTS DON'T MATTER", "AI CAN'T READ")                                                 | Something crossed out or upside down; a confident character against the crowd                                     | `bold`, `question`           |
| `identity`   | "This is for people like me"         | A claim about the viewer ("NO CODE NEEDED", "SUPPORT TEAMS: 2× FASTER")                                                       | Someone who looks like the viewer at their desk, or their tool/workplace                                          | `card`, `bold`, `title`      |
| `news`       | "I need to know this now"            | What changed, as a fact ("IT READS VIDEO NOW", "FREE SINCE MAY")                                                              | The new thing, big, with a date/`sticker`; energetic scene                                                        | `bold`, `title`              |
| `joke`       | "Ha. And it's true"                  | A known saying twisted into the claim: set-up + punchline ("THE BEST PLACE TO HIDE A DEAD BODY IS THE SECOND PAGE OF GOOGLE") | The joke made literal (a skeleton for "dead body") + the real proof small on a screen; the face reacts and points | `generated`                  |

How to use it:

- **Read the promise in `brief.md`** and write one claim per angle (9 lines, a minute's work: each a statement the script proves), in the video's language and at the viewer level. Pick the two strongest, from **different** rows. **The default pair follows the video's click-bait level** (`"clickbait"`, script playbook › Titles):

  | Level       | A vs B                                                                                                       | Example words                            |
  | ----------- | ------------------------------------------------------------------------------------------------------------ | ---------------------------------------- |
  | 0–1         | `explain` vs `proof`: the topic or a plain fact; a topic label or a question is fine                         | "PROMPT CACHING", "CACHED = 90% CHEAPER" |
  | 2           | `explain` vs `desire`, one with a number                                                                     | "IT REUSES YOUR PROMPT", "HALF THE BILL" |
  | 3 (default) | a number the video proves vs a curiosity gap (`number` layout or a figure in the claim, against `curiosity`) | "90% CHEAPER", "ONE SETTING"             |
  | 4–5         | `curiosity` vs `fear` or `contrarian`; hype words are fine if the `claim` is paid off                        | "STOP PAYING TWICE", "YOU'RE OVERPAYING" |

  Use another pair when the topic has no honest number: `curiosity` vs `desire` (question or payoff?), `desire` vs `fear` (gain or loss?), `curiosity` vs `proof` (question or evidence?). For low viewer levels (0–2) keep the words plain and concrete (beginners click what they understand). `render-thumbnails.mjs` reads the level from the video's `style.json`: at 0–1 it doesn't warn on a topic label or a question, at 4–5 it doesn't warn on hype, and every variant still needs its `claim`.

- **Words and image must pull the same way.** A `fear` headline over a smiling, bright scene sends mixed signals; a `desire` headline over a ✕ does too. The character's pose follows the angle (`desire` → `cheer` or `wave`, `fear` → `shock` or `sad`, `curiosity` → `think` or `shrug`, `explain` → `neutral` or `point`, `joke` → `point` or `cheer`; the `mascot` field has `neutral` · `shrug` · `shock` · `wave`, a `scene` cast has all nine poses).
- **Don't over-promise.** `desire` and `fear` must be paid off in the video (the script delivers that outcome or names that mistake); `news` must be actually new; `proof` shows what really happens on screen.
- **Same title, different angle.** The title stays fixed in the test, so the thumbnail angle shouldn't repeat it: if the title is `explain`, an `explain` thumbnail wastes the space; prefer `desire`, `fear` or `curiosity` against it.
- Write the angle in each variant (`"angle": "fear"`, ignored by the renderer) and in the `hypothesis`: "A bets on desire (the better result), B bets on fear (the mistake to avoid)". When Test & compare picks a winner, record it with its angle in the topic sheet's `thumbnail_winner` (`A (desire)`), so the channel learns which angles work for its audience and starts the next test from the winner.
- A third variant (`"C"`) is a good place to try an angle the channel hasn't tested yet.
- **The channel's preferred styles come first** (`thumbs.prefer`, `thumbs.avoid`; see `thumbnail-layouts-detail.md`): they replace the click-bait level's default pair, as long as the video can fill them honestly. The click-bait level still sets the words.

## Make the claim literal (visual metaphor)

The strongest thumbnails turn the claim into **one picture you get in a second**, often a joke. The reference is a thumbnail for a video on AI search: the headline "The best place to hide a dead body (and never get cited by AI) is the second page of Google" on the right, a presenter in a yellow hoodie on the left pointing at a laptop, a skeleton in sunglasses leaning on their shoulder, and the laptop showing Page 1 (bright, little AI mascots searching with magnifiers) next to Page 2 (dark, a cobweb, a skull and a bone). What it does, and what every layout can borrow:

| What it does                                   | In the example                                                                      | How to use it in any layout                                                                                                 |
| ---------------------------------------------- | ----------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **The claim, made literal**                    | "dead body" → a skeleton in sunglasses with an arm on the presenter's shoulder      | pick the noun in the claim that can be drawn (a grave, a leak, a cage, a bin) and put it in the `scene` props or the prompt |
| **A face that reacts and points at the proof** | the presenter, delighted, finger pointing at the laptop                             | the character's pose follows the angle (`point`, `shock`, `cheer`); the gesture leads the eye to the proof                  |
| **The argument in miniature, on a screen**     | the laptop: Page 1 (bright, AI mascots searching) vs Page 2 (dark, cobweb, a skull) | a `versus` panel, a `chat`, or a laptop/phone prop showing the before and after                                             |
| **Eye path: face → words → proof**             | face left, sentence top right, laptop bottom right                                  | headline on one side, subject on the other, proof under the headline; never three things in a row                           |
| **Warm subject, cool background**              | yellow hoodie on dark navy with a glow behind him                                   | `dark` theme + a warm character/prop; the accent colour only on the punchline                                               |
| **One highlight, at most one underline**       | HIDE A DEAD BODY on a yellow brush stroke; NEVER underlined                         | `highlight` on the punchline, `underline` (optional) on the one twist word                                                  |
| **The product people search for, by its logo** | the Google wordmark ends the sentence                                               | a `[name]` logo token, only when the video is about that product (Rules in `thumbnail-playbook.md`)                                                    |

Draft the metaphor with the angles: write the claim, then ask "what does this look like if it were literally true?" The answer is the picture; if it needs explaining, it's the wrong metaphor. A template layout gets it through `scene` (cast pose + props); a `generated` variant draws it.

**No face? A character does the same job.** The reacting, pointing face doesn't have to be a real person: your channel's mascot can lean in, point at the laptop and grin, with the skeleton leaning on it instead of on the presenter. The whole picture is then drawn in the character's style (a bold cartoon on the same dark-blue background with a warm glow), and the eye path, the proof on the screen and the headline stay exactly the same. A real face still tends to win (Rules in `thumbnail-playbook.md`), so this is a variant to test against the face, or the stand-in until there's a photo. A ghost mascot also fits a whole family of jokes on its own, about death, hiding and being ignored ("ghosted by ChatGPT", "invisible to AI", "dead on page 2"): there it is the metaphor and the reactor at once.

## What makes the two variants a real test

A and B must test **one hypothesis**, not two colour schemes. Write it in the spec's `hypothesis` field as "A bets on X, B bets on Y". The default test is **two angles** (above). Once the channel knows its winning angle, keep it on both and test the format instead:

| A                                                   | B                                                     | Question it answers                       |
| --------------------------------------------------- | ----------------------------------------------------- | ----------------------------------------- |
| `bold`: the claim in 2–4 huge words + face or ghost | `chat`: the actual prompt/answer that fails or works  | Does the promise or the proof get clicks? |
| `bold` with a face showing a reaction               | `bold`, same words, no face (mascot instead)          | Does the presenter's face help?           |
| `generated` joke with the presenter (`image.photo`) | the same joke, the mascot instead (`image.character`) | Does a real face beat the mascot?         |
| `versus`: before ✕ / after ✓                        | `bold`: only the outcome                              | Contrast or curiosity?                    |
| `question`: "AI MADE THIS" over the scene           | `mood`: "IT FORGETS YOU", the problem, darker scene   | The result or the problem?                |
| `card`: the claim in a sentence ("It reads tokens") | `title`: the claim stacked ("ONE TEXT FILE" + tag)    | Sentence or stacked words?                |

Keep everything else equal when you can (theme, sticker, logo), so the result means something.
