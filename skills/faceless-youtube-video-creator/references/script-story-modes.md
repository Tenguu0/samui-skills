# Script story modes — the `story` look and Story teller

Detail for [script-playbook.md](script-playbook.md). Open this only when `style.json` sets `"style": "story"` or `"mode": "storyteller"`; a plain list video never needs it.

## Story-telling (the `story` look)

When `style.json` has `"style": "story"`, the script tells a story instead of walking through a list. The structure doesn't change: the same seven sections, markers and timing, so `script-stats.mjs` still passes. How they're filled does:

- **Hook = a cold open on a moment that names the problem.** A person, a time, a problem, told in the present tense, with the problem in the first sentence: "It's 11 p.m. and the support chatbot just approved a refund. It shouldn't have." The surprise comes out of the scene; the topic doesn't wait for it (The hook check: no "Picture this", no scene-setting before the problem).
- **Intro**: the question the story raises, the channel reminder, and what the viewer gets by staying ("by the end you'll know the four things that would have stopped that reply").
- **Each idea is a small story**, the five beats wearing story clothes:
  1. situation: who, where, what they tried;
  2. what broke: the failure, shown with the real artifact;
  3. the turn: what changed;
  4. the lesson: the claim, said once, plainly;
  5. bridge: a question the next idea answers.

  Keep one thread (the same team or the same problem) running through all of them when the material allows.

- **Mid hook**: where the story stands, the subscribe ask, then raise the stakes for the second half.
- **Summary**: back to the opening scene, replayed with the lessons applied ("Same queue, same 11 p.m. This time…").
- **Outro**: as usual (channel reminder, subscribe, next video).
- **Slides**: fewer `points`, more `statement`, `word` and `quote`. Proof stays real: a `doc`, `table` or `chat` with the actual artifact, never an invented one. Scenes are told, not illustrated with fake screenshots.
- **Honesty**: a story built from real events uses the real details (anonymised: no customer names). A composite or hypothetical scene says so in the voiceover ("picture a team that…").

## Writing for Story teller (`"mode": "storyteller"`)

A Story teller video draws **one picture per sentence** (video playbook › Story teller mode). The structure, markers, beats and tones don't change; the sentences do, because each one has to be seen:

- **Sentences you can picture.** A subject doing something somewhere: "The bot answered in under a second" draws; "this has implications for efficiency" doesn't, so say what the viewer would see ("Maya closed eleven tickets before her coffee went cold"). An abstract idea gets a concrete metaphor, said and drawn.
- **One sentence per line, 6–20 words** (about 2–7 s of voice). Vary the length: a short one lands a beat ("It wasn't."), a longer one carries a scene. Past about 30 words the picture stays up too long: split it.
- **One thread.** Keep the same people and places through an idea, named in prompts as `{Name}` and described once in `style.json` `"characters"`: the pictures then read as one story, not a slideshow of strangers. No real people, brands or logos in a prompt.
- **Shots like a storyboard.** Open a scene wide (where we are), go closer for the detail and the feeling (a face lighting up, a hand on the mouse), pull back for the turn. Don't repeat the same framing three pictures in a row, and don't redraw the previous picture with one change unless that change is the point.
- **Prompts in English** (the house image style is English), whatever the video's language; the voice and any slide text stay in the video's language.
- **Light follows the mode.** With `"imageMode": "day"`, sentences set in daytime and well-lit places draw best; a run of night scenes makes the whole video feel heavy, so keep night for the one scene that needs it.
- **Proof stays proof.** Numbers, real outputs and documents still go on `number`, `table`, `doc` or `chat` slides; a picture illustrates, it never proves.
