"""Runs inside the Chatterbox virtual environment. Loads one model once, then generates every take.

stdin : {"action": "generate" | "load", "model": "nano|turbo|en|multi|zh", "device": "cpu", "home": "/runtime/dir",
         "ref": "/abs/ref.wav" | null, "exaggeration": null, "cfg_weight": null, "t2s": true,
         "takes": [{"text": "...", "lang": "en", "seed": 1, "out": "/abs/path.wav"}, ...]}
stdout: one JSON event per line: {"event": "loaded", "secs": ..} / {"event": "done", "take": {...}}
"""
import json
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")


def emit(ev):
    print(json.dumps(ev, ensure_ascii=False), flush=True)


def load(model, device, home):
    if model in ("nano", "turbo"):
        from chatterbox.tts_turbo import ChatterboxTurboTTS
        return ChatterboxTurboTTS.from_pretrained(device=device, nano=model == "nano")
    if model == "en":
        from chatterbox.tts import ChatterboxTTS
        return ChatterboxTTS.from_pretrained(device=device)
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    if model == "multi":
        return ChatterboxMultilingualTTS.from_pretrained(device=device, t3_model="v3")
    # Chinese fine-tune: its file names differ from what the main code expects. Link the Hugging Face
    # snapshot files under the expected names and relax the s3gen load (only the two tokenizer buffers
    # may be missing).
    from huggingface_hub import snapshot_download
    from chatterbox.models.s3gen import S3Gen
    src = Path(snapshot_download("ResembleAI/Chatterbox-Multilingual-zh-cmn"))
    dst = Path(home) / "models" / "zh-cmn"
    dst.mkdir(parents=True, exist_ok=True)
    for name, target in {"s3gen.pt": "s3gen_v3.pt", "ve.pt": "ve.pt", "conds.pt": "conds.pt",
                         "t3_zh_cmn.safetensors": "t3_zh_cmn.safetensors",
                         "grapheme_mtl_merged_expanded_v1.json": "grapheme_mtl_merged_expanded_v1.json"}.items():
        link = dst / name
        if link.is_symlink() or link.exists():
            link.unlink()
        link.symlink_to(src / target)
    original = S3Gen.load_state_dict

    def relaxed(self, state, strict=True, **kw):
        missing, unexpected = original(self, state, strict=False, **kw)
        bad = [k for k in missing if k not in ("tokenizer._mel_filters", "tokenizer.window")]
        if bad or unexpected:
            raise RuntimeError(f"s3gen weights do not match: {bad} {unexpected}")

    S3Gen.load_state_dict = relaxed
    return ChatterboxMultilingualTTS.from_local(dst, device, t3_model="t3_zh_cmn.safetensors")


def main():
    req = json.load(sys.stdin)
    model_key, device = req["model"], req.get("device") or "cpu"
    t0 = time.time()
    m = load(model_key, device, req["home"])
    emit({"event": "loaded", "secs": round(time.time() - t0, 1)})
    if req.get("action") == "load":
        return

    import soundfile as sf
    import torch

    t2s = None
    kw = {k: req[k] for k in ("exaggeration", "cfg_weight") if req.get(k) is not None}
    for take in req["takes"]:
        t = time.time()
        try:
            text = take["text"]
            # Chinese lines must be Simplified: Traditional input misreads even everyday words.
            if req.get("t2s", True) and take["lang"] == "zh" and model_key in ("zh", "multi"):
                if t2s is None:
                    import opencc
                    t2s = opencc.OpenCC("tw2s").convert
                text = t2s(text)
            torch.manual_seed(take["seed"])
            if model_key in ("multi", "zh"):
                w = m.generate(text, language_id=take["lang"], audio_prompt_path=req.get("ref"), **kw)
            else:
                w = m.generate(text, audio_prompt_path=req.get("ref"), **kw)
            w = w.squeeze(0).cpu().numpy()
            sf.write(take["out"], w, m.sr)
            emit({"event": "done", "take": {**take, "ok": True, "text_sent": text, "sr": m.sr,
                                            "secs": round(time.time() - t, 2), "audio_secs": round(len(w) / m.sr, 2)}})
        except Exception as e:  # report and continue with the next take
            emit({"event": "done", "take": {**take, "ok": False, "error": f"{type(e).__name__}: {e}"}})


if __name__ == "__main__":
    main()
