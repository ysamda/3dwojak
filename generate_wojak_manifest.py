
from pathlib import Path
import json

root = Path(__file__).resolve().parent
folder = root / "images" / "characters" / "wojak"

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

print(f"Updated gallery: {len(files)} images")
print(f"Created: {manifest}")
