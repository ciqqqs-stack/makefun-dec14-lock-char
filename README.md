# Lock the Character, Lock the Look

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/ciqqqs-stack/makefun-dec14-lock-char/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/ciqqqs-stack/makefun-dec14-lock-char/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

```
1) REFERENCE SHEET: front/side/back, 6 expressions, 4 poses, plain bg. Anchors verbatim always: [face/eyes/brows]+[hair]+[fixed outfit]+[3 hex colours]+[proportions: 4 heads tall]+[signature prop].
2) LOCK: same seed family + ref image (character weight .7-.9) or LoRA; freeze wardrobe/prop/palette/bg style, vary only [action/expression/scene]; seed shots from last approved frame, cut on movement.
3) SHOT: "[anchors], [action+expression], [scene], [camera/move], [lighting], [style: flat 2D cel], 16:9" Negative: new face/hair/outfit, extra fingers, morphing, flicker, text.
4) SOUND: one voice [age/pitch/accent/pace], same TTS ID+settings; dialogue first, time shots to it, lip-sync stresses; ambience low, music -12dB under speech, SFX on action.
5) FINISH: assemble in order, reject anchor failures; drift=raise ref weight/reseed, flicker=denoise+interpolate 24/30fps, artifacts=inpaint; upscale 2x last; export 1080p H.264, -14 LUFS. Voice shift: regenerate, never pitch-shift.
```

## Why it works

Identity is locked three ways at once — verbatim anchors, a reference sheet, and seed/reference-image (or LoRA) weights — while only action, expression and scene vary. Dialogue is recorded first so lip-sync, music ducking and SFX cue to the voice, and the finish step gives a checkable fix for each failure mode (drift, flicker, artifacts, voice shift) plus concrete export settings.

## Usage

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`) and prints it. Standard library only.

## License

MIT
