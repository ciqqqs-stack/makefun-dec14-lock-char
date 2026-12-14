#!/usr/bin/env python3
"""Reusable character-consistency video formula, runnable end to end."""
import os
from pathlib import Path

ENTRY = (
    "1) REFERENCE SHEET: front/side/back, 6 expressions, 4 poses, plain bg. "
    "Anchors verbatim always: [face/eyes/brows]+[hair]+[fixed outfit]+"
    "[3 hex colours]+[proportions: 4 heads tall]+[signature prop].\n"
    "2) LOCK: same seed family + ref image (character weight .7-.9) or LoRA; "
    "freeze wardrobe/prop/palette/bg style, vary only "
    "[action/expression/scene]; seed shots from last approved frame, cut on "
    "movement.\n"
    '3) SHOT: "[anchors], [action+expression], [scene], [camera/move], '
    '[lighting], [style: flat 2D cel], 16:9" Negative: new face/hair/outfit, '
    "extra fingers, morphing, flicker, text.\n"
    "4) SOUND: one voice [age/pitch/accent/pace], same TTS ID+settings; "
    "dialogue first, time shots to it, lip-sync stresses; ambience low, "
    "music -12dB under speech, SFX on action.\n"
    "5) FINISH: assemble in order, reject anchor failures; drift=raise ref "
    "weight/reseed, flicker=denoise+interpolate 24/30fps, artifacts=inpaint; "
    "upscale 2x last; export 1080p H.264, -14 LUFS. Voice shift: regenerate, "
    "never pitch-shift."
)
MAX_CHARS = 1000


def validate(text: str) -> None:
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
