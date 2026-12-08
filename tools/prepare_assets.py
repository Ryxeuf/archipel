"""Build the visual trial catalogues from prepared sources (Python + Pillow)."""
import argparse
import base64
import hashlib
import io
import json
import re
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RAW = Path("assets/raw/pilot-01")
PROCESSED = Path("assets/processed/pilot-01")
FRAME = (64, 64)
ANCHOR = (32, 53)
ALPHA_MIN = 96
DECK_KEYS = ("chart_table", "food_reserve", "workbench", "bunk_beds")
PILOT02 = Path("data/assets/archipel-art-pilot-02/assets/processed/pilot-02")
TERRAIN_KEYS = ("grass", "sand", "street", "grass-sand-06", "grass-sand-0c", "grass-sand-0e")
SHORE_DIR = Path("assets/processed/pilot-02")
SHORE_KEYS = ("sand", "grass-sand-06", "grass-sand-0c")


def clean(image):
    # Keep the largest connected silhouette. Detached speckles and low-alpha
    # matte are sheet artefacts on these eight manually selected objects.
    alpha = image.getchannel("A")
    mask = alpha.point(lambda a: 255 if a >= ALPHA_MIN else 0)
    remaining = mask.copy()
    largest = None
    area = 0
    while box := remaining.getbbox():
        y = box[1]
        x = remaining.crop((0, y, image.width, y + 1)).getbbox()[0]
        before = remaining.copy()
        ImageDraw.floodfill(remaining, (x, y), 0)
        component = ImageChops.difference(before, remaining)
        count = component.histogram()[255]
        if count > area:
            largest, area = component, count
    if not area:
        raise ValueError("Empty crop")
    result = Image.new("RGBA", image.size)
    result.paste(image, mask=largest)
    return result.crop(largest.getbbox())


def verify_sources(raw):
    inventory = json.loads((raw / "source-inventory.json").read_text(encoding="utf-8"))
    hashes = {}
    for sheet in inventory["sheets"]:
        source = raw / Path(sheet["path"]).name
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        if digest != sheet["sha256"]:
            raise ValueError(f"Source changed: {source}")
        with Image.open(source) as image:
            if image.format != "PNG" or image.mode != "RGBA" or list(image.size) != sheet["size"]:
                raise ValueError(f"Unexpected source format: {source}")
            image.verify()
        hashes[source.name] = digest
    return hashes


def smoothstep(value):
    value = max(0, min(1, value))
    return value * value * (3 - 2 * value)


def shore_tile(key, land, water):
    shore = Image.new("RGBA", land.size)
    for y in range(land.height):
        for x in range(land.width):
            pixel = land.getpixel((x, y))
            if not pixel[3]:
                continue
            # Use the same logical (u, v) pixel centres as the Pilot 02 tiles.
            across = (x + .5 - 32) / 64
            down = (y + .5) / 32
            u, v = across + down, down - across
            # Sand at the corner borders water on two sides. The continuations
            # have one water edge and fade out as the grass fraction increases.
            distance, grass = {
                "sand": (min(u, v), 0),
                "grass-sand-06": (v, u),
                "grass-sand-0c": (u, v),
            }[key]
            sand = 1 - smoothstep((grass - .34) / .32)
            fade = sand * (1 - smoothstep(distance / .19))
            blend = sand * (1 - smoothstep((distance - .07) / .24))
            sea = water.getpixel((x, y))
            rgb = tuple(round(a + (b - a) * blend) for a, b in zip(pixel[:3], sea[:3]))
            shore.putpixel((x, y), (*rgb, round(255 * (1 - fade))))
    return shore


def terrain_registry(root, output):
    source = root / PILOT02
    meta = json.loads((source / "manifest.json").read_text(encoding="utf-8"))["tiles"]
    registry = {}
    generated = []
    diamond = None
    tiles = {}
    for key in (*TERRAIN_KEYS, "water-shallow"):
        entry = meta["tiles"][key]
        png = (source / entry["file"]).read_bytes()
        with Image.open(io.BytesIO(png)) as image:
            if (image.format, image.mode, image.size, entry["anchor"]) != ("PNG", "RGBA", (64, 32), [32, 16]):
                raise ValueError(f"{key}: expected a 64 × 32 RGBA terrain PNG with anchor (32, 16)")
            alpha = image.getchannel("A")
            if diamond is None:
                diamond = alpha.tobytes()
                if alpha.histogram()[255] != 1024 or alpha.histogram()[0] != 1024:
                    raise ValueError(f"{key}: expected an opaque isometric surface")
            elif alpha.tobytes() != diamond:
                raise ValueError(f"{key}: terrain tile changes the shared alpha geometry")
            if key in SHORE_KEYS or key == "water-shallow":
                tiles[key] = image.copy()
        if key == "water-shallow":
            continue
        registry[key] = dict(width=64, height=32, anchor=entry["anchor"],
                             src="data:image/png;base64," + base64.b64encode(png).decode("ascii"))
    for key in SHORE_KEYS:
        shore = shore_tile(key, tiles[key], tiles["water-shallow"])
        buffer = io.BytesIO()
        shore.save(buffer, format="PNG", optimize=True)
        path = (SHORE_DIR / f"shore-{key}.png").as_posix()
        png = buffer.getvalue()
        output[path] = png
        name = "shore-" + key
        registry[name] = dict(width=64, height=32, anchor=meta["anchor"],
                              src="data:image/png;base64," + base64.b64encode(png).decode("ascii"))
        generated.append(dict(
            id=f"pilot02.{name}", file=path, size=meta["tileSize"], anchor=meta["anchor"],
            sources=[(PILOT02 / meta["tiles"][source]["file"]).as_posix()
                     for source in (key, "water-shallow")],
            sha256=hashlib.sha256(png).hexdigest(),
        ))
    return registry, generated


def build(root=ROOT):
    raw = root / RAW
    hashes = verify_sources(raw)
    state_hashes = verify_sources(raw / "states")
    verified = hashes | {f"states/{name}": digest for name, digest in state_hashes.items()}
    assets, registry, output = [], {}, {}
    keys = set()
    rectangles = {}
    recipes = json.loads((root / "assets/pilot-01-crops.json").read_text(encoding="utf-8"))
    for recipe in recipes:
        key, filename, box = recipe["key"], recipe["source"], recipe["crop"]
        if not re.fullmatch(r"[a-z][a-z0-9_]*", key) or filename not in verified:
            raise ValueError(f"{key}: invalid key or unverified source {filename}")
        if key in keys:
            raise ValueError(f"{key}: duplicate key")
        keys.add(key)
        with Image.open(raw / filename) as source:
            x, y, right, bottom = box
            if not (0 <= x < right <= source.width and 0 <= y < bottom <= source.height):
                raise ValueError(f"{key}: crop outside sheet")
            previous = rectangles.setdefault(filename, [])
            for x0, y0, x1, y1 in previous:
                if x < x1 and right > x0 and y < y1 and bottom > y0:
                    raise ValueError(f"{key}: overlapping crops")
            previous.append(box)
            sprite = clean(source.crop(box))
        sprite.thumbnail(recipe["maxSize"], Image.Resampling.LANCZOS)
        contact_x, contact_y = recipe["contact"]
        if not (0 <= contact_x < sprite.width and 0 <= contact_y < sprite.height):
            raise ValueError(f"{key}: ground contact outside sprite")
        left, top = ANCHOR[0] - contact_x, ANCHOR[1] - contact_y
        if not (0 < left < FRAME[0] - sprite.width and 0 < top < FRAME[1] - sprite.height):
            raise ValueError(f"{key}: missing transparent frame margin")
        frame = Image.new("RGBA", FRAME)
        frame.paste(sprite, (left, top))
        buffer = io.BytesIO()
        frame.save(buffer, format="PNG", optimize=True)
        png = buffer.getvalue()
        path = (PROCESSED / f"{key}.png").as_posix()
        output[path] = png
        legacy = recipe.get("legacyKey")
        assets.append(dict(
            id=f"pilot01.{key}", file=path, source=filename, crop=box,
            size=FRAME, bounds=frame.getchannel("A").getbbox(), anchor=ANCHOR,
            footprint=[1, 1], scale=84/64 if legacy else None,
            state="pilot" if legacy else "prepared", animation=None,
            legacyKey=legacy, fallback=legacy or "procedural",
            sha256=hashlib.sha256(png).hexdigest(),
        ))
        if legacy:
            if legacy in registry:
                raise ValueError(f"{key}: duplicate legacy key {legacy}")
            registry[legacy] = dict(
                width=FRAME[0], height=FRAME[1], anchor=ANCHOR,
                src="data:image/png;base64," + base64.b64encode(png).decode("ascii"),
            )
    by_id = {asset["id"]: asset for asset in assets}
    deck = {}
    for key in DECK_KEYS:
        asset = by_id.get(f"pilot01.{key}")
        if asset is None:
            raise ValueError(f"{key}: missing prepared deck sprite")
        width, height = asset["size"]
        png = output[asset["file"]]
        deck[key] = dict(width=width, height=height, anchor=asset["anchor"],
                         src="data:image/png;base64," + base64.b64encode(png).decode("ascii"))
    terrain, shore = terrain_registry(root, output)
    manifest = dict(sourceRoot=RAW.as_posix(), sha256=hashes, stateSourceSha256=state_hashes,
                    alphaMin=ALPHA_MIN, assets=assets, pilot02Shore=shore)
    output["assets/manifest.json"] = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    output["src/assets.generated.js"] = (
        "// Generated by tools/prepare_assets.py.\nconst PILOT_ASSETS = "
        + json.dumps(registry, indent=2) + ";\nconst PILOT_TERRAIN = "
        + json.dumps(terrain, indent=2) + ";\nconst PILOT_DECK = "
        + json.dumps(deck, indent=2) + ";\n"
    ).encode("utf-8")
    return output


def check_outputs(root, output):
    for folder in (PROCESSED, SHORE_DIR):
        for path in sorted((root / folder).glob("*.png")):
            if path.relative_to(root).as_posix() not in output:
                raise ValueError(f"PNG has no recipe: {path.relative_to(root)}")
    for name, blob in output.items():
        path = root / name
        if not path.exists() or path.read_bytes() != blob:
            raise ValueError(f"Stale generated file: {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify every generated file byte for byte.")
    args = parser.parse_args()
    try:
        output = build()
        if args.check:
            check_outputs(ROOT, output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    if not args.check:
        for name, blob in output.items():
            path = ROOT / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(blob)
    print("Pilot assets are up to date." if args.check else "Pilot assets generated.")
