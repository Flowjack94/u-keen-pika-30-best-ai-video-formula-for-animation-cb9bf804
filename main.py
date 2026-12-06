#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
The formula is a compact, repeatable recipe: a character sheet + fixed seed +
reference image lock the character, one voice ID + a stated sound design lock
the sound, and fixed resolution/style/motion lock the look, applied scene by
scene to the Milo and the Rain Lantern example story.
"""

import os

ENTRY = """AI ANIMATION FORMULA
1. CHARACTER (paste verbatim every prompt): "Milo, orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D." Seed 424242 fixed. One turnaround PNG = start frame every scene; re-roll if scarf/eyes change.
2. PROMPT TEMPLATE: "[sheet] + [action verb] + [light/mood], Pixar-style 3D, 9:16, 24fps, soft warm light, smooth motion, no text."
3. TOOLCHAIN: Midjourney v6 (--ar 9:16 --style raw --seed 424242) → Runway Gen-4 img2video, 5s, locked camera, motion 3/10 → ElevenLabs (voice ID locked, 0.45/0.80) → CapCut.
4. SOUND: rain loop -18dB, piano 72BPM C-major, Milo's meow = same voice ID; music -12dB under dialogue.
5. SCENES (Milo + Rain Lantern): S1 "walks alone in rain, lantern unlit." S2 "lantern lights gold, rain turns to sparkles." S3 "shares light with friends under one umbrella."
6. CARRY: each scene ends on the next scene's first frame; same seed, sheet, voice ID, "Warm Gold" LUT; QC eyes/scarf/glow in all 3 scenes, re-roll only the scene that breaks."""


def main():
    # Entry gate: the competition caps the formula at 1000 chars.
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
