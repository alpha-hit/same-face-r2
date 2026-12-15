"""Round-2 same-face formula entry (<=1000 chars to /output/entry.txt).

Three original candidates drafted in-session:
A) FIVE-POINT PASSPORT: five point-at-able face anchors repeated verbatim,
   pinned light numbers, reject if fewer than 4 of 5 anchors survive.
   CHOSEN: most checkable by a stranger, scenes can stay short, the 4/5
   reject rule gives the checklist a hard pass/fail a judge can verify.
B) SEED-AND-SENTENCE: fix a numeric seed plus one identity sentence.
   Rejected: seeds do not transfer between image models, so a stranger
   with a different tool cannot reproduce the face; weak reusability.
C) WARDROBE UNIFORM: same coat/hat/glasses in every scene as the lock.
   Rejected: clothing is not a face; the first costume change breaks it
   and it says nothing about light, so it fails two of three locks.
"""
import os

ENTRY = """5-POINT PASSPORT: change scene, never anchors.
COPY: "Ines Duarte, 34, oval face, eyes one eye-width apart, slit left brow, 4mm mole left of chin, front-tooth gap, black centre-parted jaw-length hair; [SCENE]; [POSE=chin level]; [WARDROBE=rust coat]; [CAMERA=85mm eye-level waist-up]; STYLE 35mm photo, fine grain, matte skin, only teal #1F4E4A/rust #B4552D/cream #EFE3CC; LIGHT 3200K key camera-left 45deg, shadow right cheek, amber hair rim, no fill."
1 Dawn ferry: wet rail, brow slit+chin mole clear, teal sea, left key.
2 Night market: laughing over steam, tooth gap, rust awning, no neon on skin.
3 Rainy library steps: cream umbrella, centre part intact, amber rim, wet hair.
REJECT unless 4+/5 anchors visible, shadow on right cheek, teal/rust/cream dominate, matte skin, natural hands.
FIX: face drifts->anchors first, cut scene words; light flips->repeat "camera-left 45deg, no fill"; colour creeps->restate hexes, ban intruder.
Reuse: swap name+5 anchors; keep slots/style/light."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
