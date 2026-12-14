[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/InfoScout-X/lock-character-look-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/InfoScout-X/lock-character-look-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

# Lock the Character, Lock the Look

- Competition: Lock the Character, Lock the Look
- Slug: `u-jackxyz72-lock-the-character-lock-the-look-5384e976`
- Prize: $2
- Deadline: 2026-12-15 20:00 (Beijing time, UTC+8)
- Entry: `main.py` (Python 3) writes a single text file to `/output/entry.txt`.

A dense, reusable AI-video formula: anchor sheet, verbatim anchor block
in every prompt, seed + reference continuity, one voice profile, and a
per-cut QC rule — regenerate the shot, never the scene.

## The entry (896 characters, limit 1000)

> LOCK: 1) Anchor sheet first: front/side/back + 6 expressions, fixed palette hexes, silhouette, hair shape, outfit, prop; name the anchors ('Milo: round face, teal hoodie #0E7C86, crescent scar, left cheek'). 2) Every prompt = anchor block verbatim + action + shot (lens/angle/move) + set/lighting + style tag; negative: 'different face, outfit change, extra fingers, morphing, flicker'. 3) Continuity: same seed + reference image (image-to-video), LoRA/character ref if supported, locked wardrobe/prop/background plate; end frame of shot N = start frame of N+1. 4) Voice: one cloned voice profile, fixed pitch/speed; record dialogue first, animate to the audio, lip-sync pass, room tone + music -18dB under speech. 5) Finish: deflicker, upscale 2x, interpolate 24fps, colour-match shots, export 1080p H.264. QC at every cut: face, outfit, prop, voice identical? If not, regenerate that shot only.

## Run

```sh
python3 main.py
```

It prints the entry and saves it to `/output/entry.txt` without a trailing
newline, byte for byte as the gate scorer reads it.
