
from pathlib import Path
import json
import re
import sys

if len(sys.argv) != 2:
    print("Usage: python3 generate_character_manifest.py CHARACTER")
    sys.exit(1)

character = sys.argv[1].lower()

if not re.fullmatch(r"[a-z0-9_-]+", character):
    sys.exit("Invalid character name.")

root = Path(__file__).resolve().parent
folder = root / "images" / "characters" / character

if not folder.is_dir():
    sys.exit(f"Folder not found: {folder}")

extensions = {".png", ".jpg", ".jpeg", ".webp", ".gif"}

files = sorted(
    [
        p.name for p in folder.iterdir()
        if p.is_file() and p.suffix.lower() in extensions
    ],
    key=str.casefold
)

manifest = folder / "images.json"

manifest.write_text(
    json.dumps(files, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8"
)

print(f"Character: {character}")
print(f"Images found: {len(files)}")
print(f"Manifest created: {manifest}")
