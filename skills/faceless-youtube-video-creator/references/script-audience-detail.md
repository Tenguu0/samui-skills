# Script audience detail — viewer levels and the developer audience

Detail for [script-playbook.md](script-playbook.md) › Viewer level. Open this when choosing a level, writing for a developer audience, or checking what proof and pictures a level expects. The main playbook keeps the one-line summary of each level and how the level shapes the hook, terms, depth, research and packaging.

## Level examples

Hook at 0–2: "you paste a long email thread and it forgets the first message"; at 4–5: "the same prompt costs 3× more after one setting change". Packaging at 0–2: "Why ChatGPT forgets what you said after 20 messages"; at 4–5: "Context windows: why 200k tokens isn't 200k". A term met again means in the app or an article; at 4–5 define only advanced terms.

## The level table in full

Examples are from an AI channel; the same scale works for any subject (gardening, finance, cooking). It is about the **viewer**, not the topic: "how a context window works" can be a level-1 video (a desk that only fits so many pages) or a level-5 one (attention cost and KV caches).

| Level | Viewer | Length (ideas) | Words | Explaining | Proof on screen | Pictures |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | new to the subject: has never done it, or barely | 8 min (2) | everyday words only; at most 2 named terms in the whole video, each one introduced with a comparison | a comparison for every idea (a new intern, a librarian, a recipe); what it does, never how | one before/after the viewer could do today, on a real artifact | a `scene` or picture for most slides; `flow` of 3 boxes at most; no code |
| 1 | has tried it a few times | 8–10 min (2–3) | plain words; ≤ 4 named terms, each defined in one sentence plus a comparison the first time | a comparison for every mechanism; one idea per slide | real prompts and answers, short | many scenes; small flows |
| 2 | does it regularly, as part of their week (the usual viewer of a practical how-to channel) | 10–12 min (3) | the common terms (prompt, context window, model) named and defined once in a sentence | a comparison for each new mechanism, then the real thing | real prompts, before/after, the settings by name | scenes for the moments, flows for processes |
| 3 | enthusiast: knows the tools and the options, compares approaches | 15 min (4) | product and AI terms used freely after a one-line definition the first time | the mechanism in plain words, comparisons only where they save time | real prompts, configs, side-by-side outputs, numbers | flows and docs more than scenes |
| 4 | practitioner: does it for work, builds on it, knows the jargon | 15–18 min (4) | the technical vocabulary (tokens, temperature, system prompt, API, JSON) without defining the basics; define advanced terms | how it works and the trade-offs, with numbers (limits, costs, latency) | code, API calls, configs, measurements, failure cases | flows of 5–7 boxes, docs, tables; scenes only for the hook and the catch |
| 5 | expert or professional in the field | 18–20 min (4–5) | precise terms, nothing basic defined; name the mechanisms, papers and models | the mechanism itself, the trade-offs, the edge cases, what the evidence does and doesn't show | benchmarks, papers (with sources), code, measurements | diagrams of the mechanism; at most one comparison in the whole video |

### Audience: developer (solo / indie)

An audience is **who** the viewer is; the level is **how deep** the AI part goes. `"audience": "developer"` in `style.json` (saved with a level, 4 by default; 3 for a developer new to AI, 5 for one who already trains or evaluates models) is for someone who writes code for a living or ships side projects alone: fluent in their stack, short on time, maybe new to how LLMs work. On top of the level's row:

- **Hook**: a moment from their week: the AI-written function that passed review and broke prod, the API bill after a weekend launch, the agent that looped for an hour. A number they'd feel (cost, latency, lines, hours).
- **Comparisons**: from programming, not from everyday life: the context window as a fixed-size buffer, the system prompt as config, a token as a variable-length encoding, embeddings as a hash that keeps meaning, temperature as a random seed's spread. One per mechanism, reused through the video.
- **Words**: software words (API, JSON, endpoint, SDK, regex, webhook, env var, repo, deploy, latency) are never defined; it talks down. AI terms still follow the level (defined once at 3, assumed at 4–5).
- **Proof on screen**: real code, terminal output, a diff, a config, a request and its response, a bill or a timing (`doc` slides, `chat` for prompts), at least once per idea. Name the tools (an SDK, an editor's AI assistant, a CLI) only when the video uses them, and never invent output.
- **Ideas**: things they can paste into their project today: the pattern, the guard, the setting, the eval, with its cost and the case where it fails. Solo means no team to catch mistakes: favour checks they can automate.
- **Packaging**: the stack or the tool in the title and thumbnail words ("LLM API: cut your bill in half", `identity` angle: "FOR SOLO DEVS"); the description links the code if there is a repo or gist.

`script-stats.mjs` with `"audience": "developer"`: the software words above don't count toward the level's term ceiling (they do count toward the level 4–5 floor), and a video with no `doc` slide warns.
