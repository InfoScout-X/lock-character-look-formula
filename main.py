"""Lock the Character, Lock the Look.

Anchor sheet, verbatim anchor block, seed + reference continuity,
one voice profile, deflicker/upscale finish, per-cut QC.
Gate: /output/entry.txt, UTF-8, 1-1000 characters, not only whitespace.
Revised: every brief item (anchors, template, seed/ref, voice, QC) kept
checkable inside 896 characters; nothing generic left standing.
"""

import os

TEXT = (
    "LOCK: 1) Anchor sheet first: front/side/back + 6 expressions, fixed palette hexes, "
    "silhouette, hair shape, outfit, prop; name the anchors ('Milo: round face, teal hoodie "
    "#0E7C86, crescent scar, left cheek'). 2) Every prompt = anchor block verbatim + action + "
    "shot (lens/angle/move) + set/lighting + style tag; negative: 'different face, outfit "
    "change, extra fingers, morphing, flicker'. 3) Continuity: same seed + reference image "
    "(image-to-video), LoRA/character ref if supported, locked wardrobe/prop/background "
    "plate; end frame of shot N = start frame of N+1. 4) Voice: one cloned voice profile, "
    "fixed pitch/speed; record dialogue first, animate to the audio, lip-sync pass, room "
    "tone + music -18dB under speech. 5) Finish: deflicker, upscale 2x, interpolate 24fps, "
    "colour-match shots, export 1080p H.264. QC at every cut: face, outfit, prop, voice "
    "identical? If not, regenerate that shot only."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
