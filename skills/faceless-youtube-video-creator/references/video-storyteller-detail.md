# Story teller mode — detail

Detail for [video-playbook.md](video-playbook.md). Open when `"mode": "storyteller"` is set or being chosen.


`"mode": "storyteller"` in `style.json` (asked in SKILL.md §1b; any look): **a generated illustration for every sentence**, so the picture follows the voice like a picture book read aloud. It needs generated illustrations (`"illustrations": true`), or your own pictures as `src`. Not to be confused with the `story` look (no branding), which is about colours and chrome.

```markdown
## [HOOK]

> SLIDE {"layout":"illustration","prompt":"{Maya} at her desk on a bright Monday morning, sunlight through tall windows, buried under sticky notes, a cold cup of coffee beside her"}

Monday morning, and Maya was already forty tickets behind.

> SLIDE {"layout":"illustration","prompt":"close-up of a tall stack of paper envelopes on a sunlit desk, each stamped with the same question mark"}

Forty-three of them, all asking the same question.

> BEAT
```

- **One sentence, one line, one picture.** Every spoken line is a single sentence, and every line has its own `illustration` cue right above it. `script-stats.mjs` and the renderer stop on a line with two sentences or a picture with two lines (`storyteller.mjs` splits sentences on `.` `?` `!` `…` before a capital, skipping abbreviations and initials). The subscribe and end slides are exempt.
- **The prompt draws the sentence**: what the voice says, as a concrete shot (who, doing what, where, the light, the mood). The light follows `imageMode`: in `day`, daylight and light backgrounds, with night only when the sentence is about the night; in `dark`, any light the story wants. An abstract sentence gets its metaphor ("trust breaks quietly" → a glass bridge with one hairline crack). Never words in the picture: the voice says them. How to write for it: script playbook › Writing for Story teller.
- **Recurring characters.** Describe each recurring person, animal, place or object once in `style.json`, and name it in a prompt as `{Maya}` or `{the office}`:

  ```json
  "characters": {
    "Maya": "a support agent in her 30s with short red hair, round glasses and a green denim jacket",
    "the office": "a small open-plan office with tall windows, plants and yellow desk lamps"
  }
  ```

  Every prompt that names one gets its description, plus an instruction to draw it the same way each time; the look's `imageStyle` keeps the drawing style constant. An unknown `{Name}` stops the checker and the generator. Editing a description regenerates every picture that names it (the file name is a hash of the full prompt). The vector `cast` (mascot, person, robot) also works on an illustration: drawn by the renderer, identical in every shot.

- **Proof stays real.** A real number, table, doc or chat still goes on its own slide (`number`, `table`, `doc`, `chat`), one sentence under it like any other. Keep those to about one sentence in five (the checker warns past that).
- **Timing.** The sentence sets the cut, not the pace: a picture holds as long as its sentence, up to 12 s (the render stops past about 15 s: split the sentence, each half with its own picture). At any pace the pictures dissolve into each other (0.3 s) and still pictures push in slowly. With animations on, the camera is `auto` by default and each picture takes the next move in turn (push, pan right, drift, pan left, pull, rise); a cue's own `camera` wins, and `layers`, `cast`, `fx` and `marks` work as usual.
- **How many pictures.** About one per sentence: roughly 100 for an 8-minute video, 150 for 12 minutes, 250 for 20. `gen-images.mjs` generates 4 at a time (`--jobs`), at `medium` quality unless `"imageQuality"` (or `--quality`) says otherwise; `--dry-run` gives the exact count before anything is billed. Identical prompts are generated once, so returning to the same establishing shot costs nothing.
