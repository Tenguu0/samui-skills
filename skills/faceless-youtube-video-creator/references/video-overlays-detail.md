# Overlays, pins, captions and sound — detail

Detail for [video-playbook.md](video-playbook.md). Open when writing `over`/`pin`/`unpin`, or setting captions, `sfx`, `music`, `steps: "auto"` or `sidekick`.

## Overlays and pins

Optional, per cue, the same in a long video and a Short (`scripts/overlays.mjs` checks them; `script-stats.mjs` runs the same checks before any render). They're how a slide gets the layered, "overloaded" feel: things popping in over the picture while the voice says them, and a value that stays on screen across the cuts.

**`over`**: one item or a list, drawn over the slide, each popping in at `at`: a word (or a few) of that slide's own voiceover (the moment it's spoken, estimated from the voice's real length) or seconds after the slide starts; without `at`, with the slide.

```text
> SLIDE {"layout":"statement","text":"Give it a **folder**.","over":{"type":"sticker","text":"Way fewer credits","sub":"same video","pos":"right","at":"folder"}}
> SLIDE {"layout":"scene","bg":"desk","cast":["robot:think"],"over":[{"type":"chip","text":"Attempt 2","icon":"🔁","pos":"top-right","at":"tries"}]}
```

| `type` | Draws | Fields |
| --- | --- | --- |
| `sticker` | a tilted callout in the accent colour that bounces in: the punchline | `text`, `sub`, `tilt` (degrees, default −6) |
| `chip` | a pill tag: a step, a state, a label | `text`, `icon` (an emoji or a short symbol) |
| `card` | a dark card that rises in: a definition, a rule, a quick aside | `title`, `text`, `icon` |
| `meter` | a bar that fills while its number counts: credits, a score, a progress | `label`, `value`, `from` (0), `max` (100), `suffix` (`%` when max is 100), `prefix`, `tone`, `icon`, `vs` ({label, value}: a second bar to compare), `framed` |
| `steps` | a stepper: where the viewer is in a list, what's done, what's left | `items` (2–8 short labels), `current` (index from 0, or a label), `done` (how many are ticked; default: the ones before `current`). Too wide: only the current chip keeps its label, then only it shows, after "n/N" |
| `character` | the mascot, a person or a robot in a corner, acting a pose | `who` (`mascot` · `ghost` · `person` · `robot`), `pose` (`neutral` · `wave` · `talk` · `point` · `shrug` · `shock` · `think` · `cheer` · `sad`); as a pin, `pos` is a corner (`bottom-right` · `bottom-left` · `top-right` · `top-left`) |

Every item also takes `pos`: `center` (default) · `top` · `bottom` · `left` · `right` · `top-left` · `top-right` · `bottom-left` · `bottom-right` (inside the frame's safe area: a Short's column, above a long video's captions band, clear of any pins), or `[x, y]` from 0 to 1 of the whole frame. A meter's `tone` is `auto` (red under a third, the accent colour up to two thirds, green above; it changes as the bar fills) or `accent` · `main` · `good` · `bad`. Overlays may cover the slide's text (popping over is their job); keep them off the words the viewer must read.

**`pin`**: an item with an `id` that **stays on screen from its cue until `unpin`**, across slides (chapter cards, subscribe and end don't show it). Pins stack at the top (default) or the bottom (`pos`). A later `pin` with the same `id` changes only what it gives, at its own `at`: a meter fills from its last value to the new one, anything else pulses.

```text
> SLIDE {"layout":"scene","bg":"night","cast":["person:think"],"pin":{"id":"credits","type":"meter","label":"Your AI credits","icon":"🪙","value":13,"at":"credits"}}
> SLIDE {"layout":"scene","bg":"desk","cast":["robot:think"],"pin":{"id":"credits","value":45,"at":"again"}}
> SLIDE {"layout":"statement","text":"Done.","unpin":"credits"}
```

`unpin` takes an id, a list of ids, or `true` (all). A pin never covers the slide's heading, the label or the wordmark (the render stops and says so: pin it at the other edge or shorten the text).

A pinned `steps` row steps on with `current` (the new chip bounces, the finished one gets its tick); a pinned `character` changes `pose` (the old pose holds until the change's `at`, then the new one acts). A stepper over a list's payoff:

```text
> SLIDE {"layout":"statement","text":"HyperFrames","pin":{"id":"list","type":"steps","items":["HyperFrames","GSAP","Blender","Shotcraft"],"current":0}}
> SLIDE {"layout":"versus","a":{"label":"No skill","demo":"ball","ease":"linear"},"b":{"label":"GSAP skill","demo":"ball","ease":"bounce"},"win":"b","pin":{"id":"list","current":1}}
> SLIDE {"layout":"statement","text":"Which first?","unpin":"list"}
```

**The stepper and the sidekick as settings** (each off by default; a look never turns them on):

- **`"steps": "auto"`** (a long video): one chip per `[IDEA]` (its title, shortened past 26 characters), pinned at the top from the idea's first slide, stepping on at each next idea, kept through the mid hook and gone after the last idea. It replaces the "Idea n of N" label. Needs 2–8 ideas (the render warns and skips it otherwise). A Short has no ideas: pin a `steps` item by hand.
- **`"sidekick"`**: `on` (the look's mascot) or `ghost` · `person` · `robot`. It comes in waving on the first slide and reacts: a cue's `"react": "<pose>"` (or `{"pose": "shock", "at": "<word>"}`), else the slide's first toned line (`surprise` → shock, `excited` → cheer, `suspense` and `intrigue` → think, `warm` → wave, `playful` → talk, `serious` → neutral). A big reaction (wave, shrug, shock, cheer, sad) lasts one slide, then it settles to neutral; calm poses hold. It sits in the bottom-right corner (above a long video's captions band), moves to the next free corner when the slide's content, an overlay or a pin is there (in a long video, then a smaller seat in the right margin), and sits out a slide with no free corner or with characters of its own (`scene`, `illustration` with a cast). Filming: a slide where it comes in or changes pose is filmed like an overlay.

**Rendering.** A slide with an overlay, or a pin that comes in or changes, is filmed frame by frame like an animated slide, even with animations off (then only the overlays move). Overlays keep their word timing: they don't speed up with a short slide's entrance. Pins that just stay on screen are part of the still picture. With `"sfx"` on, they come with their own sounds (Sound, below).

## Captions

Burned into the video, drawn by the page in the look's display font (white, outlined in the theme's ink). `style.json` `"captions"`, off by default in a long video:

| Value | What |
| --- | --- |
| `auto` | the default: `chunk` in a Short, none in a long video |
| `chunk` | 2–4 words at a time (up to 3 words or ≈ 16 characters, always ending at punctuation) |
| `karaoke` | the same chunks, word by word: the words said so far, the spoken one in the accent colour, and `**emphasis**` from the script boxed |
| `pill` | the same chunks, word by word: each word pops in as it's spoken (a little larger for its first two frames), the spoken one in an accent pill, `**emphasis**` in the accent colour |
| `off` | none (`false` works too) |

A Short shows them in the band under the slide (y ≈ 1270–1440). A long video shows them in a band at the bottom (y ≈ 900–1030), and its slides keep clear of it (the content box ends higher). For karaoke and pill, wrap the words to box in `**…**` in the spoken line (`So I give it a **folder**.`): the voice reads the line without the marks, and the `.srt` never shows them. Word timing is an estimate (each take's real length shared out by characters, a little longer after commas and full stops), the same for every voice.

## Sound

Off by default; each its own setting, mixed under the voice before the loudness pass:

- **`"sfx"`**: `off` · `light` (a pop when a sticker, card, meter or the sidekick comes in, a tick for a chip, a stepper or a pin that changes (the sidekick changes pose silently), a ding when a meter lands, a low punch on `word` slides, a whoosh at a `grid`'s focus pull and a ding when a `versus` winner lights up, both only with a `focusAt`) · `on` (also a whoosh on every new slide, peaking on the cut; best at pace 5–6). A cue's own `"sfx"` wins: `false` keeps that slide's start silent, or a name (`whoosh` · `pop` · `ding` · `tick` · `punch`) plays it there; an overlay or pin takes `"sfx"` the same way. The sounds are synthesised with ffmpeg (original, nothing to license), cached in `$W/video/sfx/`. Up to three at once; one more is dropped (the render says how many). `"sfxVolume"` (0.5; 0–2).
- **`"music"`**: `off` or a file the user supplies (path relative to `$W`, or absolute): looped under the whole video, faded in (1.5 s) and out (2.5 s), and ducked while the voice speaks (a sidechain compressor keyed on the voice). `"musicVolume"` (0.15; 0–1). Only a track the user has the rights to (their own, licensed, or royalty-free for YouTube).
