"""Turn a voiceover spec into narration audio plus caption timings.

Usage: python scripts/tts.py voice/<name>.json

Spec:  {"name": "short01_coffee",
        "voice": "auto",            # or a fixed id like "bm_george"
        "tone": ["warning", "deep"], # what the video needs, matched to voice/voices.json
        "speed": 1.05,
        "lines": ["Six dollars a day.", "..."]}

With "auto", the script picks the voice whose tones best match `tone`, skipping
any voice used in the last RECENT videos (kept in audio/voice_log.json), so each
video gets its own fitting voice. The choice is written back into the spec.

Out:   audio/<name>.wav           narration, 24 kHz mono
       audio/<name>.timings.json  [{"text", "start", "end"}] per line, for captions
"""
import json, sys, pathlib, random
import numpy as np
import soundfile as sf
from kokoro import KPipeline

SR, RECENT = 24000, 12
root = pathlib.Path(".")
spec_path = pathlib.Path(sys.argv[1])
spec = json.loads(spec_path.read_text())
catalog = {k: v for k, v in json.loads((root / "voice/voices.json").read_text()).items()
           if not k.startswith("_")}
out = root / "audio"; out.mkdir(exist_ok=True)
log_path = out / "voice_log.json"
log = json.loads(log_path.read_text()) if log_path.exists() else []

voice = spec.get("voice", "auto")
if voice == "auto":
    recent = {e["voice"] for e in log[-RECENT:]}
    want = set(spec.get("tone", []))
    pool = [v for v in catalog if v not in recent] or list(catalog)
    random.seed(spec["name"])  # same spec -> same pick, so reruns are stable
    random.shuffle(pool)
    voice = max(pool, key=lambda v: len(want & set(catalog[v])))
    spec["voice"] = voice
    spec_path.write_text(json.dumps(spec, indent=1) + "\n")

pipe = KPipeline(lang_code=voice[0])  # 'a' American, 'b' British
clips, timings, t = [], [], 0.0
for line in spec["lines"]:
    # every sentence is its own clip; "|" marks a reveal. Pauses: reveal > full stop > comma (natural)
    import re
    parts, segs, pos = [], [], 0
    chunks = []
    for j, piece in enumerate(line.split("|")):
        for k, sent in enumerate(x for x in re.split(r"(?<=[.?!])\s+", piece.strip()) if x):
            chunks.append(("reveal" if j and not k else "stop", sent))
    for n, (kind, sent) in enumerate(chunks):
        a = np.concatenate([np.asarray(x) for _, _, x in pipe(sent, voice=voice, speed=spec.get("speed", 1.0))])
        if parts:
            z = int(spec.get("pause" if kind == "reveal" else "stop", .6 if kind == "reveal" else .42) * SR)
            parts.append(np.zeros(z, dtype=a.dtype)); pos += z
        segs.append([round(pos / SR, 3), round((pos + len(a)) / SR, 3), kind if n else "first"])
        parts.append(a); pos += len(a)
    audio = np.concatenate(parts)
    line = " ".join(s.strip() for s in line.split("|"))
    dur = len(audio) / SR
    timings.append({"text": line, "start": round(t, 3), "end": round(t + dur, 3), "segs": [[round(t + a, 3), round(t + b, 3), k] for a, b, k in segs]})
    GAP = spec.get("gap", .15); clips += [audio, np.zeros(int(GAP * SR), dtype=audio.dtype)]
    t += dur + spec.get("gap", .15)

sf.write(out / f"{spec['name']}.wav", np.concatenate(clips), SR)
(out / f"{spec['name']}.timings.json").write_text(json.dumps(timings, indent=1))
log.append({"name": spec["name"], "voice": voice})
log_path.write_text(json.dumps(log, indent=1))
print(f"{spec['name']}: {voice}, {t:.1f}s, {len(timings)} lines")
