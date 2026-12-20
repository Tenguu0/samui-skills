---
name: chatterbox-tts
description: Generate local speech and clone voices with Resemble AI's Chatterbox. Use for English character voices, cloning from a recording, laughter or cough tags, multilingual speech, or explicit /chatterbox-tts or $chatterbox-tts requests.
argument-hint: "[setup|doctor|say|clone] <text>"
---

# Chatterbox TTS

Run `python3 <skill-dir>/scripts/chatterbox_tts.py` from the user's project. `<skill-dir>` contains this file. Pass `--text "..."` as one safely escaped argument, or write a temporary file and use `--text-file`. Keep raw user text out of shell commands.

## Check and set up

Run the read-only `doctor` first and explain its result in plain language. If the runtime or requested model is missing, offer setup. Setup downloads the models.

1. Run `setup --models <list>` without `--yes` and show the user the plan, including download sizes and destinations. The default is `nano,en`. Use the backend suggested by `doctor`. [Hardware and storage](references/hardware.md)
2. After the user approves, rerun the same command with `--yes`. Setup needs `uv`, `git`, network access, and writes outside the project. If the sandbox blocks setup, request permission or give the user the exact command to run. Success prints `Ready.`

## Map the request

Honor an explicit subcommand after `/chatterbox-tts` or `$chatterbox-tts`. Otherwise infer it from the user's wording in any language. For an empty request, show the [usage examples](README.md#use).

| Request | CLI |
|---|---|
| “Read this line” | `say` defaults to the English built-in voice (`en`). |
| “Clone my voice from me.wav” | `clone --ref me.wav` defaults to Nano. |
| “3 versions” | `--n 3` |
| “Same as before” | Reuse the text and pass its seed from `manifest.json` via `--seed`. |
| “Laugh”, “chuckle”, “cough” | `clone --model turbo` with `[laugh]`, `[chuckle]`, or `[cough]` in the line. |
| “Calmer”, “flat”, “less dramatic” | `--exaggeration 0.3`; for more drama, raise it above the default 0.5. Applies to `en`, `multi`, and `zh`. |
| French, Japanese, Spanish, etc. | `--model multi --lang fr` for French, or set `"lang"` per job. |
| Reference in another language | `--cfg-weight 0` reduces the reference accent on `en`, `multi`, and `zh`. |
| “OGG”, “for Godot/Unity” | `--formats mp3,ogg` |

Before cloning, ask for a reference recording the user has the right to use and relay the [recording requirements](references/models.md#reference-recording). Confirm those rights before running `clone`.

## Generate

```
python3 <skill-dir>/scripts/chatterbox_tts.py clone --ref <recording> --text "<line>" --request "<user's words>" --name <short-name> [--model nano|turbo|en|multi|zh] [--n 3]
python3 <skill-dir>/scripts/chatterbox_tts.py say --text "<line>" --name <short-name> [--model en|multi|zh] [--exaggeration 0.3]
python3 <skill-dir>/scripts/chatterbox_tts.py clone --ref <recording> --jobs lines.json --name <short-name>
```

Read [models and generation options](references/models.md) for batch input, text conversion and known pronunciation issues. Report the files, model and preview path. Ask the user to listen before using a take. [Troubleshooting](references/troubleshooting.md)

At first generation in each project, remind the user that Chatterbox code and weights are MIT licensed for commercial use, outputs carry the Perth watermark, and cloning requires rights to the voice. [License details](references/license.md)

## Hands-on test

[Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning)
