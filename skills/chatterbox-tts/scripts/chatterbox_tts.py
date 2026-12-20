#!/usr/bin/env python3
"""chatterbox-tts CLI: read text or clone a voice on your own computer with Resemble AI's Chatterbox.

Subcommands
  doctor            Read-only check: system, tools, what is installed.
  setup             Show an install plan; with --yes, install the runtime and download the chosen models.
  say               Read text with a built-in voice (models en, multi, zh).
  clone             Read text in a voice cloned from a reference recording (all models).

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
The model runs inside its own virtual environment (scripts/worker.py).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_VERSION = "0.2.0"
SKILL_NAME = "chatterbox-tts"
SKILL_DIR = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get("CHATTERBOX_TTS_HOME") or os.environ.get("CHATTERBOX_HOME")
            or Path.home() / ".local/share/chatterbox-tts").expanduser()
VENV = HOME / ".venv"
PY = VENV / "bin" / "python"
STATE = HOME / "state.json"
HF_HOME = Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).expanduser()

# Install from GitHub: the PyPI release is older (multilingual V2 adds a dozen seconds of noise after
# each line, and it has no Nano or Chinese fine-tune). setuptools<81: the Perth watermarker still
# imports pkg_resources, which newer setuptools removed.
PKGS = ["chatterbox-tts @ git+https://github.com/resemble-ai/chatterbox", "setuptools<81", "opencc", "soundfile"]
TORCH_CPU_INDEX = "https://download.pytorch.org/whl/cpu"

MODELS = {
    "nano":  {"desc": "Nano, 110M params, English, clone only. Fastest and most accurate in tests", "builtin": False, "clone_s": 4},
    "turbo": {"desc": "Turbo, 350M params, English, clone only. Understands [laugh] [chuckle] [cough]", "builtin": False, "clone_s": 9},
    "en":    {"desc": "Original, 500M params, English, built-in voice or clone, exaggeration control", "builtin": True, "say_s": 18, "clone_s": 20},
    "multi": {"desc": "Multilingual V3, 500M params, 23 languages, one built-in voice or clone", "builtin": True, "say_s": 20, "clone_s": 24},
    "zh":    {"desc": "Chinese fine-tune (zh-cmn), 500M params, built-in voice or clone", "builtin": True, "say_s": 21, "clone_s": 25},
}
MULTI_LANGS = "ar da de el en es fi fr he hi it ja ko ms nl no pl pt ru sv sw tr zh".split()
MIN_REF_SECS = 5.0


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def save_state(st: dict) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=2))


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "line"


def audio_secs(path: Path) -> float | None:
    if not shutil.which("ffprobe"):
        return None
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True)
    try:
        return round(float(r.stdout.strip()), 2)
    except ValueError:
        return None


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        info["ram_gb"] = None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    info["tools"] = {t: bool(shutil.which(t)) for t in ("uv", "git", "ffmpeg")}
    nvidia = bool(shutil.which("nvidia-smi")) and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0
    mac_arm = (info["os"], info["arch"]) == ("Darwin", "arm64")
    info["gpus"] = ["nvidia"] if nvidia else (["apple-mps"] if mac_arm else [])
    if info["os"] == "Windows":
        info["recommended"] = "none"
        info["why"] = "Native Windows is not supported. Install WSL2 (Ubuntu), run your agent inside Ubuntu and use this skill there."
    elif mac_arm:
        info["recommended"] = "mps"
        info["why"] = "Apple Silicon: Chatterbox runs on the GPU through PyTorch MPS (cpu also works)."
    elif info["os"] == "Darwin":
        info["recommended"] = "none"
        info["why"] = ("Intel Macs are not supported: Chatterbox requires PyTorch 2.6, which has no Intel macOS build. "
                       "Use a Mac with Apple Silicon or a Linux machine.")
    elif nvidia:
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU found. The cpu backend also works (Nano clones a line in about 4 s on a laptop CPU)."
    else:
        info["recommended"] = "cpu"
        info["why"] = "Chatterbox runs on the CPU: Nano clones an English line in about 4 s on a 6-core laptop."
    return info


def installed() -> dict:
    st = load_state()
    runtime = PY.exists()
    ok = runtime and run([str(PY), "-c", "import chatterbox, opencc, soundfile"], capture_output=True).returncode == 0
    return {"runtime": runtime, "packages_ok": ok, "models": st.get("models", []), "device": st.get("device")}


def cmd_doctor(a) -> int:
    info = detect()
    inst = installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "home": str(HOME), "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL_NAME} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none (CPU works)'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Runtime    {HOME}")
    if not inst["runtime"]:
        say("Installed  nothing yet. Run setup.")
    else:
        say(f"Packages   {'OK' if inst['packages_ok'] else 'BROKEN (run setup --yes again)'}")
        say(f"Models     {', '.join(inst['models']) or 'none downloaded yet'}  (device {inst['device']})")
    say(f"Suggested  {info['recommended']}: {info['why']}")
    return 0


# ---------------------------------------------------------------- setup
def plan(backend: str, models: list[str], mac: bool = False) -> dict:
    torch_src = ("torch from PyPI (macOS build with MPS)" if mac else
                 f"torch from the PyTorch CPU index ({TORCH_CPU_INDEX})" if backend == "cpu" else "torch from PyPI (CUDA build)")
    env_label = "macOS" if mac else ("CPU" if backend == "cpu" else "CUDA")
    return {
        "backend": backend, "models": models, "home": str(HOME),
        "writes": [str(HOME), str(HF_HOME)],
        "steps": [
            f"uv venv --python 3.11 {VENV}",
            "install chatterbox-tts from GitHub (resemble-ai/chatterbox), setuptools<81, opencc, soundfile; " + torch_src,
            "load each chosen model once, which downloads its weights into the Hugging Face cache: " + ", ".join(models),
        ] + ([f"link the Chinese fine-tune files into {HOME / 'models/zh-cmn'}"] if "zh" in models else []),
        "downloads": [
            {"what": f"Python environment (PyTorch {env_label}, chatterbox)",
             "size": "~1.5 GB" if backend == "cpu" or mac else "several GB"},
        ] + [{"what": f"model {m}: {MODELS[m]['desc']}", "size": "~1-3 GB"} for m in models],
        "notes": ["Weights are public: no Hugging Face account needed.",
                  "Resemble AI ended Chatterbox as a research project in August 2026: code and weights stay available "
                  "under MIT, with no new releases."]
                 + (["macOS tools: xcode-select --install (git), brew install uv ffmpeg (ffmpeg trims and converts the output)."]
                    if mac else []),
    }


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}  models={', '.join(p['models'])}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:")
    for d in p["downloads"]:
        say(f"  - {d['what']} ({d['size']})")
    for n in p["notes"]:
        say(f"Note: {n}")


def cmd_setup(a) -> int:
    info = detect()
    if info["os"] == "Windows":
        raise SystemExit(info["why"])
    mac = info["os"] == "Darwin"
    if info["recommended"] == "none" and mac:
        raise SystemExit(info["why"])
    backend = info["recommended"] if a.backend == "auto" else a.backend
    if backend == "cuda" and mac:
        raise SystemExit("CUDA is not available on macOS. Use --backend auto.")
    if backend == "mps" and not mac:
        raise SystemExit("mps needs a Mac with Apple Silicon.")
    models = [m.strip() for m in a.models.split(",") if m.strip()]
    bad = [m for m in models if m not in MODELS]
    if bad:
        raise SystemExit(f"unknown model(s): {', '.join(bad)} (choose from {', '.join(MODELS)})")
    p = plan(backend, models, mac)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    for t in ("uv", "git"):
        if not shutil.which(t):
            raise SystemExit(f"{t} is required")
    if not shutil.which("ffmpeg"):
        say("Warning: ffmpeg is missing. Generation will keep raw WAV files only until you install it.")
    HOME.mkdir(parents=True, exist_ok=True)
    if not PY.exists():
        run(["uv", "venv", "-q", "--python", "3.11", str(VENV)], check=True)
    extra = ["--extra-index-url", TORCH_CPU_INDEX, "--index-strategy", "unsafe-best-match"] \
        if backend == "cpu" and not mac else []
    r = run(["uv", "pip", "install", "-q", "-p", str(PY), *extra, *PKGS])
    if r.returncode != 0:
        raise SystemExit("package install failed (see output above)")
    st = load_state()
    done = set(st.get("models", []))
    for m in models:
        say(f"Downloading and loading {m} ...")
        res = worker({"action": "load", "model": m, "device": backend, "home": str(HOME), "takes": []}, offline=False)
        if res.get("loaded"):
            done.add(m)
        else:
            raise SystemExit(f"Could not load {m}: {res.get('error', '')[-800:]}")
    save_state({"device": backend, "models": sorted(done), "skill_version": SKILL_VERSION,
                "installed_at": dt.datetime.now().isoformat(timespec="seconds")})
    say(f"\nReady. Chatterbox on {backend}: {', '.join(sorted(done))}")
    return 0


# ---------------------------------------------------------------- generate
def worker(payload: dict, offline: bool = False) -> dict:
    """Run scripts/worker.py in the runtime. Returns {"loaded": bool, "takes": [...], "error": str}."""
    env = {**os.environ, "PYTHONWARNINGS": "ignore"}
    if payload.get("device") == "mps":
        env.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")  # run the few ops MPS lacks on the CPU
    if offline:
        env["HF_HUB_OFFLINE"] = "1"
    p = subprocess.Popen([str(PY), str(SKILL_DIR / "scripts" / "worker.py")], text=True, stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    p.stdin.write(json.dumps(payload))
    p.stdin.close()
    out = {"loaded": False, "takes": []}
    for line in p.stdout:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") == "loaded":
            out["loaded"] = True
            say(f"  model {payload['model']} loaded ({ev['secs']} s)")
        elif ev.get("event") == "done":
            t = ev["take"]
            out["takes"].append(t)
            say(f"  {Path(t['out']).stem}: {'done' if t['ok'] else 'FAILED'}"
                + (f" ({t['secs']} s for {t['audio_secs']} s of audio)" if t["ok"] else f" ({t.get('error', '')[:200]})"))
    err = p.stderr.read()
    p.wait()
    out["error"] = err[-2000:]
    return out


def ff(args: list[str]) -> bool:
    return run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True).returncode == 0


def post(raw: Path, outdir: Path, stem: str, sr: int, a) -> dict:
    """Trim silence, 30 ms fade-out, loudness to -16 LUFS; WAV + MP3 (+ OGG). The raw output is kept."""
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg") or a.no_post:
        return files
    lufs = a.loudness if a.loudness is not None else -16
    chain = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
             "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse,"
             f"loudnorm=I={lufs}:TP=-1.5:LRA=11")
    wav = outdir / f"{stem}.wav"
    if not ff(["-i", str(raw), "-af", chain, "-ar", str(sr), str(wav)]):
        return files
    files["wav"] = wav.name
    for fmt in a.formats:
        out = outdir / f"{stem}.{fmt}"
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        if ff(["-i", str(wav), *codec, str(out)]):
            files[fmt] = out.name
    return files


def preview_page(outdir: Path, manifest: dict) -> None:
    rows = []
    for it in manifest["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        rows.append(f"<tr><td>{html.escape(it['id'])}</td><td>seed {it['seed']}</td>"
                    f"<td>{html.escape(it['text'])}</td>"
                    f"<td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td></tr>")
    voice = "cloned from " + Path(manifest["reference"]).name if manifest.get("reference") else "built-in voice"
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(manifest['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}"
            "td{padding:6px 10px;vertical-align:top}th{text-align:left;padding:6px 10px}</style>"
            f"<h1>{html.escape(manifest['name'])}</h1>"
            f"<p>Chatterbox {html.escape(manifest['model'])} · {html.escape(voice)} · device {html.escape(manifest['device'])}"
            f" · {len(rows)} take(s)</p>"
            f"<table><tr><th>File</th><th>Seed</th><th>Text</th><th></th></tr>{''.join(rows)}</table>"
            "<p><small>Generated locally with Chatterbox (Resemble AI, MIT). Every file carries Resemble's "
            "inaudible Perth watermark.</small></p>")
    (outdir / "index.html").write_text(page)


def read_lines(a) -> list[dict]:
    if a.jobs:
        lines = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        if not isinstance(lines, list) or not all(isinstance(j, dict) and j.get("text") for j in lines):
            raise SystemExit("--jobs must be a JSON array of objects with at least a \"text\" field")
        return lines
    text = Path(a.text_file).read_text(encoding="utf-8").strip() if a.text_file else (a.text or "").strip()
    if not text:
        raise SystemExit("Text is required (--text, --text-file or --jobs)")
    return [{"text": text}]


def cmd_generate(a) -> int:
    clone = a.cmd == "clone"
    model = a.model or ("nano" if clone else "en")
    if not clone and not MODELS[model]["builtin"]:
        raise SystemExit(f"{model} has no built-in voice: use `clone` with a reference recording, or --model en/multi/zh")
    if model in ("nano", "turbo") and (a.exaggeration is not None or a.cfg_weight is not None):
        raise SystemExit("--exaggeration and --cfg-weight work with en, multi and zh only")
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    ref = None
    if clone:
        ref = Path(a.ref).expanduser().resolve()
        if not ref.is_file():
            raise SystemExit(f"Reference recording not found: {a.ref}")
        secs = audio_secs(ref)
        if secs is not None and secs < MIN_REF_SECS:
            raise SystemExit(f"The reference is {secs} s long. Chatterbox needs at least 5 s (5-10 s is best).")
    lines = read_lines(a)
    name = slugify(a.name or (lines[0].get("id") if a.jobs else lines[0]["text"]) or "line")
    base = Path(a.out_dir or f"{SKILL_NAME}-output").resolve()
    outdir = base / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")

    default_lang = a.lang if model == "multi" else ("zh" if model == "zh" else "en")
    if model == "multi" and default_lang not in MULTI_LANGS:
        raise SystemExit(f"--lang must be one of: {' '.join(MULTI_LANGS)}")
    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    takes = []
    for i, j in enumerate(lines, 1):
        jid = slugify(str(j.get("id") or (name if len(lines) == 1 else f"{name}-{i:02d}")))
        for s in seeds:
            stem = f"{jid}-seed{s}"
            takes.append({"id": stem, "text": " ".join(j["text"].split()), "lang": j.get("lang", default_lang),
                          "seed": s, "out": str(outdir / "raw" / f"{stem}.wav")})
    device = a.device or load_state().get("device") or "cpu"
    payload = {"action": "generate", "model": model, "device": device, "home": str(HOME),
               "ref": str(ref) if ref else None, "exaggeration": a.exaggeration, "cfg_weight": a.cfg_weight,
               "t2s": not a.no_t2s, "takes": takes}

    if a.dry_run:
        say(f"Dry run: {len(takes)} take(s) with {model} on {device}"
            + (f", cloned from {ref}" if ref else ", built-in voice") + f" -> {outdir}")
        for t in takes:
            say(f"  {t['id']}: [{t['lang']}] {t['text']}")
        say("Nothing was generated.")
        return 0
    if not PY.exists():
        raise SystemExit("Not set up yet. Run: doctor, then setup")
    if model not in load_state().get("models", []):
        raise SystemExit(f"Model '{model}' is not downloaded. Run: setup --models {model} (then --yes)")

    (outdir / "raw").mkdir(parents=True)
    say(f"Generating {len(takes)} take(s) with Chatterbox {model} on {device} ...")
    res = worker(payload, offline=False)  # weights are already cached by setup
    if not res["loaded"]:
        say(res["error"][-1500:])
    by_out = {r["out"]: r for r in res["takes"]}
    items = []
    for t in takes:
        r = by_out.get(t["out"], {"ok": False, "error": res["error"][-800:]})
        it = {"id": t["id"], "text": t["text"], "text_sent": r.get("text_sent", t["text"]), "lang": t["lang"],
              "seed": t["seed"], "ok": bool(r.get("ok")), "gen_secs": r.get("secs"), "audio_secs": r.get("audio_secs")}
        if it["ok"]:
            it["files"] = post(Path(t["out"]), outdir, t["id"], r.get("sr", 24000), a)
        else:
            it["error"] = r.get("error", "")
        items.append(it)
    manifest = {"skill": SKILL_NAME, "skill_version": SKILL_VERSION,
                "created": dt.datetime.now().isoformat(timespec="seconds"), "name": name, "mode": a.cmd,
                "model": model, "device": device, "reference": str(ref) if ref else None,
                "reference_secs": audio_secs(ref) if ref else None,
                "options": {"exaggeration": a.exaggeration, "cfg_weight": a.cfg_weight, "to_simplified": not a.no_t2s},
                "request": a.request or "", "watermark": "Perth (Resemble AI), inaudible",
                "post": {"enabled": not a.no_post and bool(shutil.which("ffmpeg")),
                         "loudness": a.loudness if a.loudness is not None else -16, "formats": a.formats},
                "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, manifest)
    say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
    for i in ok:
        say(f"  {i['id']}: " + ", ".join(v for k, v in i["files"].items() if k != "raw_wav"))
    if ok:
        say(f"  preview: {outdir / 'index.html'}")
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(prog="chatterbox_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", "cpu", "cuda", "mps"], default="auto")
    s.add_argument("--models", default="nano,en", help="comma list: " + ", ".join(MODELS))
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    for cmd in ("say", "clone"):
        g = sub.add_parser(cmd, help="read text with a built-in voice" if cmd == "say" else "clone a voice from a reference recording")
        g.add_argument("--text", help="the line to read")
        g.add_argument("--text-file", help="file containing the line (safer for quotes)")
        g.add_argument("--jobs", help='JSON array: [{"id", "text", "lang"?}, ...]')
        if cmd == "clone":
            g.add_argument("--ref", required=True, help="reference recording: 5-10 s, one speaker, clean, wav or mp3")
            g.add_argument("--model", choices=list(MODELS), help="default nano")
        else:
            g.add_argument("--model", choices=[m for m in MODELS if MODELS[m]["builtin"]], help="default en")
        g.add_argument("--lang", default="en", help="language code for the multi model (default en)")
        g.add_argument("--exaggeration", type=float, help="emotion intensity for en/multi/zh (official default 0.5; 0.3 for flat characters)")
        g.add_argument("--cfg-weight", type=float, help="en/multi/zh: set 0 when the reference and the line are in different languages")
        g.add_argument("--no-t2s", action="store_true", help="do not convert Chinese text to Simplified (not recommended)")
        g.add_argument("--n", type=int, default=1, help="takes per line, each with its own seed (max 10)")
        g.add_argument("--seed", type=int, help="first seed; others count up from it")
        g.add_argument("--device", choices=["cpu", "cuda", "mps"])
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--name", help="short name for the folder and files")
        g.add_argument("--out-dir", help=f"parent folder (default ./{SKILL_NAME}-output)")
        g.add_argument("--formats", type=lambda x: [f for f in x.split(",") if f in ("mp3", "ogg")], default=["mp3"],
                       help="extra formats besides WAV: mp3, ogg (default mp3)")
        g.add_argument("--loudness", type=float, help="target LUFS (default -16)")
        g.add_argument("--no-post", action="store_true", help="keep raw model output only")
        g.add_argument("--dry-run", action="store_true", help="show what would be generated, change nothing")

    a = ap.parse_args()
    if a.cmd == "doctor":
        return cmd_doctor(a)
    if a.cmd == "setup":
        return cmd_setup(a)
    return cmd_generate(a)


if __name__ == "__main__":
    sys.exit(main())
