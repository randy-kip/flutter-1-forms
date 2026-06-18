#!/usr/bin/env python3
"""Transcribe a Swahili audio file using faster-whisper (CPU).

Usage:
    python3 transcribe_swahili.py <audio_file> [model_size]

model_size: tiny | base | small | medium | large-v3  (default: medium)
Larger models = better Swahili accuracy but slower on CPU.
"""
import sys
from faster_whisper import WhisperModel

audio = sys.argv[1]
model_size = sys.argv[2] if len(sys.argv) > 2 else "medium"

# int8 quantization keeps it fast/light on CPU
model = WhisperModel(model_size, device="cpu", compute_type="int8")

segments, info = model.transcribe(
    audio,
    language="sw",          # force Swahili
    beam_size=5,
    vad_filter=True,        # skip silence
)

print(f"# detected/forced language: {info.language} (p={info.language_probability:.2f})")
print(f"# duration: {info.duration:.1f}s  model: {model_size}\n")

lines = []
for seg in segments:
    line = f"[{seg.start:6.1f} -> {seg.end:6.1f}] {seg.text.strip()}"
    print(line, flush=True)
    lines.append(seg.text.strip())

# also write a plain transcript next to the audio
out = audio.rsplit(".", 1)[0] + ".sw.txt"
with open(out, "w") as f:
    f.write(" ".join(lines).strip() + "\n")
print(f"\n# plain transcript written to: {out}")
