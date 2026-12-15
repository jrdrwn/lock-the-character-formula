#!/usr/bin/env python3
"""Lock the Character, Lock the Look — one reusable AI video formula.

Writes the formula to /output/entry.txt. Deterministic: same bytes
every run.
"""

import os
import sys

TEXT = (
    "1) Sheet: Nia,8, round face, copper bob, green bead left, mustard "
    "raincoat, red boots, head:body 1:3, #E8A33D/#C0392B/#2E6E6A; "
    "front/side/back+6 expressions, one sheet.\n"
    "2) Anchor verbatim every prompt: 'Nia, copper bob, green bead, "
    "mustard raincoat, red boots, flat cel, thick outline.'\n"
    "3) Shot=[anchor]+[action]+[locked-off 35mm]+[overcast light]; "
    "negative:'extra fingers,outfit change,new character,text.'\n"
    "4) Continuity: seed+1 per shot; sheet crop as ref image @0.8; "
    "LoRA/adapter if supported; wardrobe/props/bg fixed per scene; "
    "end on the pose the next shot starts from.\n"
    "5) Voice: one profile, fixed pitch/speed, all lines one session; "
    "lip-sync to audio, speech 6f after mouth opens; ambience bed on, "
    "music -12dB under dialogue, SFX on action frames.\n"
    "6) Finish: 720p→2x upscale→24fps interpolate→denoise; re-roll "
    "seed+100 if flicker/bead drift/melting hands; export H.264 "
    "CRF16, AAC 320k.\n"
    "Fix: face drifts→ref 0.9; outfit swaps→anchor x2; voice "
    "shifts→same profile; flicker→motion down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


def verify() -> int:
    print(TEXT)
    print(f"characters: {len(TEXT)}")
    assert 1 <= len(TEXT) <= 1000, "formula must be 1-1000 characters"
    assert TEXT.strip(), "formula must not be only white space"
    print("verify: ok (1-1000 chars, not blank)")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        raise SystemExit(verify())
    main()
