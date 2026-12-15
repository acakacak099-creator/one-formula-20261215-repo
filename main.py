import os

ENTRY = """ONE FORMULA, SAME FACE — paste LOCK verbatim every time; only [SCENE]/[POSE] change.

LOCK: "Mira, 34, heart face, dimple left cheek only, amber eyes, black bob ending at jaw, gold hoop right ear only, mole under left eye; flat gouache, dry-brush; palette ochre #D9A441, teal #1F6F6B, brick #B4472F, cream #F3E9D2, ink #22201C; warm window light frame-left 45°, shadow falling right, no fill/rim."

TEMPLATE: [LOCK] + "[SCENE], [POSE], medium shot, eye-level, same seed, character reference on. Negative: new face, second earring, dimples both cheeks, photoreal, neon, blue light."

SAME MIRA, THREE SCENES:
1. Rainy tram stop, dawn, bag of oranges, glancing into the left light.
2. Night market, laughing, steam under ochre awning, light still frame-left.
3. Library ladder, reaching for a teal book, dust in the warm shaft.

QC: dimple left only? mole? hoop right only? bob at jaw? five hexes only? shadows right? dry-brush, not glossy? Any no: regenerate, never edit LOCK to fit drift."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
