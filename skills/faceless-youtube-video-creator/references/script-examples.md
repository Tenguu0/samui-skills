# Script worked examples — hooks and tone rendering

Detail for [script-playbook.md](script-playbook.md). Open this when a hook keeps failing the hook check, when an opening or emotion line needs a worked example, or when the voice's tone rendering matters for a line.

## Hook check: weak lines and their fixes

| Weak | Mistake | Better |
| --- | --- | --- |
| Picture this. It's Sunday night, and you shipped your side project on Friday. | delay: what the video is about arrives on line 4 | Nobody recorded this video. One sentence in Claude Code made it. |
| The context you give it gets dropped from the start once the window is full. | confusion: passive, two terms, two readings | When the chat gets long, AI forgets your first messages. |
| I asked for five sources on a real question. Two didn't exist. | irrelevance: does the viewer ask AI for sources? | If you ask AI for sources, some of them don't exist. I asked for five: two were made up. |
| Here are three tips for better prompts. | disinterest: clear and relevant, but no gap | You're writing longer prompts. The fix is one line at the end. |
| ¿Quién ha fabricado el conector que le das a tu IA? | confusion: "conector" unexplained at level 0, no risk said | Un conector para tu IA puede traer órdenes escondidas. Y tu IA las obedece. |

## Hook openings and summary questions, worked

- `result`: "this sheet filled itself in 40 seconds". `failure`: "it counted two r's in strawberry". `expert`: "the people who build Claude don't make one agent per task". `old-way`: "if you still keep a 500-word prompt, that's how we used it two years ago".
- Summary `questions`: "What's the goal in one sentence? What real material can I give it? Who checks the result?"
- Bridge into the next idea: "but this only works if the model can see the whole document, which brings me to…"

## Emotion in the words, worked

- Question before answer: "So why does it forget the first message?" Withhold, then reveal: "It's not the length. It's not the model. It's where you put the instruction."
- Stakes: "that's the email that goes to your biggest client". Loop: "And the third one is the one nobody talks about." Feeling named: "this is the part that annoyed me."

## Emotional arc and tone timing

| Section | What the viewer should feel | Typical tones |
| --- | --- | --- |
| Hook | "wait, what?" about a topic already named: a question, a reveal | `intrigue` → `suspense` → `surprise` |
| Intro | trust and a promise: this is worth the time | `warm` (the reminder), plain |
| Each idea | curiosity, then the reveal (the wow line), then the honest catch | `intrigue`, `surprise` or `excited`, `serious` |
| Mid hook | relief at what they've got, then pulled into the second half | `warm` (the ask), `intrigue` or `suspense` |
| Summary | confidence: they've got it | plain, one `excited` for the one thing to do today |
| Outro | a friend saying goodbye | `warm` |

| Tone | Renderer (every voice) |
| --- | --- |
| `intrigue` | ≈ 0.25 s pause before, a little slower |
| `suspense` | ≈ 0.35 s before, clearly slower, pauses inside kept (≤ 0.5 s) |
| `surprise` | a held breath before (≈ 0.45 s), normal speed |
| `excited` | short pause, a little quicker |
| `serious` | ≈ 0.3 s before, slower and steady |
| `warm` | short pause, slightly slower |
| `playful` | short pause, a little quicker |

## How each voice renders a tone

Kokoro, the free voice, can't act: for it a tone is timing only (the pause, the speed, the pauses kept), so the words carry the emotion. The paid voices act it as well: `openai:` voices get the tone as an instruction for that line (on top of `voiceInstructions`, or a default "engaging narrator" one), `elevenlabs:` voices get more expressive settings and, on `eleven_v4` (the default) or `eleven_v3`, an audio tag (`[curious]`, `[surprised]`…).

## Emotion marking, worked

```markdown
> TONE intrigue
> You paste a long email thread into the chat. So why does it ignore the very first message?
> TONE suspense
> The answer isn't what most people think…
> TONE surprise
> It never saw it at all.
> BEAT
```
