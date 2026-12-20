# Voice — detail

Detail for [video-playbook.md](video-playbook.md). Open when choosing/setting the voice, pauses, beats, tones, or a paid voice provider.


Kokoro (82M, Apache-2.0 weights; fine for a monetised channel), running offline. Set up once into `<workspace>/.tts/` (gitignored, about 120 MB) by `render-video.mjs` itself: a Python venv with `kokoro-onnx`, plus the two model files from the kokoro-onnx GitHub release. Needs PyPI and github.com.

| Flag | Default | Notes |
| --- | --- | --- |
| `--voice` | `style.json` → `af_heart` | see the candidates below; any Kokoro voice works (`bm_george`, `bf_emma` for British) |
| `--pace` | `style.json` → `2` | 1–6; pace table in [video-playbook.md](video-playbook.md) |
| `--speed` | `0.92` Kokoro · `1.1` cloud | `voices.mjs`: Kokoro reads ≈ 185 wpm at 0.92, OpenAI ≈ 170 at 1.1 (bought at 1.0, sped up after) |
| `--gap` | `style.json` → `0.1` | silence after each slide's voice (`gap`) |
| `--section-gap` | `style.json` → `0.3` | extra silence at a section change (`sectionGap`) |
| `--max-pause` | `style.json` → `0.2` | longest pause kept inside one slide's voice (`maxPause`); Kokoro leaves ~0.4 s between sentences |
| `--beat` | `style.json` → 3×`maxPause` | the pause after a `> BEAT` line and each section's last line (`beat`, ≈ 0.6 s); `0` = none |
| `--expressive` | `style.json` → `1` | how strongly `> TONE` cues change the delivery (`expressive`); `0` = one flat tone |

**The voice keeps going.** Nothing on screen makes the voice wait: a chapter card shows over the opening of its idea's first line (1.8 s), crossfades happen while the voice runs, and between slides there's only a breath (`gap`). `tts.py` keeps Kokoro's raw take (`<id>.raw.wav`) and cuts every pause inside it down to `maxPause`, so changing the setting re-cuts without re-speaking. The only longer silences are the **beats** and the end slide's 20 s for the end screen. Measured on the first example: 332 pauses over 0.3 s (194 s) before, 10 (4 s) after. Set `"gap": 0` for no breaks at all; write bridges ("Which brings us to…") instead of relying on silence to separate sections.

**Beats.** The one place silence is wanted: after a line that has to land (the hook's promise, a wow line, a conclusion), a pause of 3× the normal one (`beat`, ≈ 0.6 s) lets the viewer process that chunk before the next idea. The renderer puts one after the last line of every section but the outro, and after every spoken line followed by a `> BEAT` cue. A beat after a slide's last line lengthens the pause after the slide (it replaces `gap` + `sectionGap` when longer); a beat after a line in the middle of a slide splits that slide's voice into takes (`<id>-1.wav`, `<id>-2.wav`) joined by the beat, and the subtitles follow. `script-stats.mjs` counts beats in its estimate. `"beat": 0` turns them all off.

**Tones.** A `> TONE <name>` cue (script playbook › Emotion and delivery; the table lives in `scripts/tones.mjs`) gives the spoken line below it its own delivery: a pause before it (the held breath before a reveal), its own speed and its own pause cap (a suspense line keeps its ellipsis). A change of tone inside a slide splits its voice into takes, like a beat, and the subtitles follow. The pause before a slide's first line only adds what the pause after the previous slide doesn't already give, and the video never opens on silence. Paid voices act the tone too (OpenAI: the tone's instruction for that line, added to `voiceInstructions` or to a default "engaging narrator" one; ElevenLabs: expressive `voice_settings`, plus an audio tag on `eleven_v4` (the default) and `eleven_v3`). `"expressive"` in `style.json` (or `--expressive`) scales it: 0 = off, 1 = default, 1.5 = more dramatic. Only the toned lines are re-spoken when it changes. The render prints how many lines carry each tone and warns when there are none.

The voice candidates offered in §1b (samples from `scripts/voice-samples.mjs`, in `<workspace>/.tts/samples/`). The descriptions follow Kokoro's own quality grades:

| Voice | Sounds like |
| --- | --- |
| `af_heart` | warm, the most natural US female; the first draft used it |
| `af_bella` | brighter and more energetic US female; suits pace 4–5 |
| `am_michael` | calm, steady US male explainer; a little less natural than the female voices |
| `ef_dora` | Spanish female, clear and friendly |
| `em_alex` | Spanish male, neutral narrator (`em_santa` is a Santa Claus voice: don't offer) |

**Paid voices (optional).** A voice name with a provider prefix uses that API instead of Kokoro, through the same cache, pause trimming and beats:

| `voice` in `style.json` | Provider | Key | Options in `style.json` |
| --- | --- | --- | --- |
| `openai:<voice>` | OpenAI speech API | `OPENAI_API_KEY` | `voiceModel` (default `gpt-4o-mini-tts`), `voiceInstructions` (tone, accent, pace in words; default: an engaging, varied narrator) |
| `elevenlabs:<voice id>` | ElevenLabs | `ELEVENLABS_API_KEY` | `voiceModel` (default `eleven_v4`, which reads the tones' audio tags; `eleven_multilingual_v2` for the older read, no tags) |

Keys come from the environment or the project's `.env`. Both are multilingual, so they speak the video's `language`. `speed` is applied afterwards with ffmpeg for them. Each line is billed once (cached by text, voice, model and instructions); changing any of those re-buys only the lines it touches. The provider's host must be reachable (`api.openai.com`, `api.elevenlabs.io`). Model names change: check the provider's docs and set `voiceModel` when a default is retired.

Only changed lines are re-spoken (cached per slide), so editing one paragraph and re-rendering takes seconds for the voice. Write numbers and symbols the way they should be said ("a hundred and twenty-eight", "Account, then Team"); the voice reads `→` and `/` badly.
