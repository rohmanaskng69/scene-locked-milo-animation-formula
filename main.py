#!/usr/bin/env python3
"""The Scene-Locked Milo Animation Formula — make.fun entry.

Writes the winning formula text (champion of 10 candidates, 26 duels;
see ../JUDGE_LOG.md) to /output/entry.txt and prints it.

The text is a fixed constant: 995 characters of UTF-8, inside the
competition gate of 1-1000 characters. It packs the whole formula into one
dense block — the verbatim character lock, the fixed sound bed, the prompt
template, the five scenes of Milo the Orange Cat and the Rain Lantern,
the five-step workflow with real render settings, the two fix rules, and
the pre-export check — so a stranger can run it without asking a question.

Deterministic by construction: no randomness, no network, no clock, no
environment reads beyond OUTPUT_DIR. Stdlib only. Exits 0 on success.

Two details are deliberate: the text has no trailing newline (a trailing
newline would still be inside the gate, but the duel-tested text is exactly
995 characters and nothing is added to it), and the text is kept short on
purpose — on an exact tie of judge win rate the smaller text places first,
so every character has to earn its place.
"""

import os
import sys

# The formula, exactly as duel-tested (995 characters, no trailing newline).
ENTRY = (
    "MILO SCENE-LOCK FORMULA. "
    "LOCK (paste verbatim in every prompt): Milo, small orange tabby, cream belly, "
    "green eyes, torn left ear, red scarf; cel-shaded, 2px soft outline, 3:4 body ratio. "
    "SOUND (same bed, all scenes): rain loop -18dB + lantern hum 110Hz -24dB + piano "
    "motif Am 60bpm; narrator whisper S1 only, no dialogue after. "
    "TEMPLATE: [LOCK]+[SCENE: action, camera, light]+[STYLE: gold vs blue, 24fps, "
    "1920x1080, H.264 CRF18]+[SOUND]. "
    "SCENES (60s): S1 rainy street 12s, wide 24mm, Milo shelters under awning; "
    "S2 alley 10s, close-up, ears down; S3 finds lantern 12s, macro, first glow; "
    "S4 lights it 14s, golden key light, hum +3dB; S5 dawn 12s, wide, lantern leads home. "
    "WORKFLOW: 1 lock sheets 2 fill 5 prompts 3 gen 3 takes/scene, seed 1000+S "
    "4 lock-check 5/5 5 ffmpeg mix, AAC 128k 48kHz, +faststart. "
    "FIX: if 2/3 takes fail the same check, tighten style tokens, never the story; "
    "if any lock trait drifts, regen that shot only. "
    "CHECK: cat, scarf, ear, eyes, outline, rain, hum, gold-vs-blue."
)

MAX_CHARS = 1000


def main() -> int:
    # Gate check, enforced by the program itself: 1-1000 chars, UTF-8.
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars, outside the 1-{MAX_CHARS} gate",
              file=sys.stderr)
        return 1
    ENTRY.encode("utf-8")  # raises if not valid UTF-8; it always is.

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
