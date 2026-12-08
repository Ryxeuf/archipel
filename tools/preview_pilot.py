"""Generate the sprite comparison and time in-memory decoding of the embedded PNGs."""
import base64
import io
import json
from pathlib import Path
from statistics import median
from timeit import repeat

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
KEYS = {"tree": "Palmier", "rock": "Rocher", "food": "Baies", "clue": "Coffre"}


def main():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    proof = Image.new("RGB", (640, 652))
    draw = ImageDraw.Draw(proof)
    for variant, (marker, title) in enumerate([
        ("const ASSETS=", "Historique"), ("const PILOT_ASSETS = ", "Pilot 01"),
    ]):
        catalog = json.JSONDecoder().raw_decode(html.split(marker, 1)[1])[0]
        blobs = []
        for col, (key, label) in enumerate(KEYS.items()):
            data = base64.b64decode(catalog[key]["src"].split(",")[1], validate=True)
            blobs.append(data)
            with Image.open(io.BytesIO(data)) as sprite:
                if sprite.size != (64, 64) or sprite.mode != "RGBA":
                    raise ValueError(f"{key}: expected a 64 × 64 RGBA sprite")
                tile = sprite.resize((128, 128), Image.Resampling.NEAREST)
            for row, (bg, fg) in enumerate([("#193748", "#f6ead4"), ("#e3dbbc", "#2a3739")]):
                x, y = col * 160, (row * 2 + variant) * 163
                draw.rectangle((x, y, x + 159, y + 162), fill=bg)
                draw.text((x + 12, y + 9), f"{title} · {label}", fill=fg)
                proof.paste(tile, (x + 16, y + 28), tile)

        def decode():
            for blob in blobs:
                with Image.open(io.BytesIO(blob)) as sprite:
                    sprite.load()

        median_ms = median(repeat(decode, number=50, repeat=7)) * 20
        print(f"{title}: {sum(map(len, blobs))} bytes, decode {median_ms:.3f} ms")
    proof.save(ROOT / "docs/screenshots/pilot01-comparaison.png")


if __name__ == "__main__":
    main()
