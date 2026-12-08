import base64
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tools import prepare_assets


class PrepareAssetsTest(unittest.TestCase):
    def test_shore_tiles_fade_into_water_and_keep_the_existing_inland_texture(self):
        output = prepare_assets.build()
        source = prepare_assets.ROOT / prepare_assets.PILOT02 / "terrain"
        for key in ("sand", "grass-sand-06", "grass-sand-0c"):
            path = f"assets/processed/pilot-02/shore-{key}.png"
            with self.subTest(key=key), Image.open(source / f"{key}.png") as inland, \
                    Image.open(io.BytesIO(output[path])) as shore:
                self.assertEqual((shore.mode, shore.size), ("RGBA", (64, 32)))
                self.assertEqual(shore.getpixel((32, 29)), inland.getpixel((32, 29)))
                self.assertLess(shore.getpixel((32, 0))[3], 40)
                self.assertEqual(shore.getpixel((0, 0))[3], 0)

    def test_build_uses_the_copied_originals_and_produces_padded_rgba(self):
        output = prepare_assets.build()
        manifest = json.loads(output["assets/manifest.json"])
        self.assertEqual(manifest["sourceRoot"], "assets/raw/pilot-01")
        self.assertEqual(len(manifest["sha256"]), 8)
        originals = (prepare_assets.ROOT /
                     "data/assets/archipel-art-pilot-01-sources/assets/raw/pilot-01")
        for name, digest in manifest["sha256"].items():
            copied = prepare_assets.ROOT / manifest["sourceRoot"] / name
            self.assertEqual(copied.read_bytes(), (originals / name).read_bytes())
            self.assertEqual(hashlib.sha256(copied.read_bytes()).hexdigest(), digest)
        self.assertEqual(set(manifest["stateSourceSha256"]), {"stump.png", "clue_empty.png"})
        for name, digest in manifest["stateSourceSha256"].items():
            path = prepare_assets.ROOT / manifest["sourceRoot"] / "states" / name
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest)
        self.assertEqual(len(manifest["assets"]), 10)
        registry = json.JSONDecoder().raw_decode(
            output["src/assets.generated.js"].decode().split("const PILOT_ASSETS = ", 1)[1]
        )[0]
        self.assertEqual(set(registry), {"tree", "rock", "food", "clue", "stump", "clue_empty"})
        for key, asset in registry.items():
            self.assertEqual(base64.b64decode(asset["src"].split(",", 1)[1], validate=True),
                             output[f"assets/processed/pilot-01/{key}.png"])
        for asset in manifest["assets"]:
            with self.subTest(asset=asset["id"]), Image.open(io.BytesIO(output[asset["file"]])) as image:
                self.assertEqual((image.mode, image.size), ("RGBA", (64, 64)))
                left, top, right, bottom = image.getchannel("A").getbbox()
                self.assertTrue(0 < left < right < 64 and 0 < top < bottom < 64)
                self.assertEqual(asset["anchor"], [32, 53])
                self.assertTrue(left <= 32 < right and top <= 53 < bottom)

    def test_duplicate_keys_cannot_overwrite_a_generated_sprite(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/raw").mkdir(parents=True)
            (root / "assets/raw/pilot-01").symlink_to(prepare_assets.ROOT / "assets/raw/pilot-01")
            recipe = json.loads((prepare_assets.ROOT / "assets/pilot-01-crops.json").read_text())
            recipe.append({**recipe[0], "crop": [0, 0, 1, 1]})
            (root / "assets/pilot-01-crops.json").write_text(json.dumps(recipe))
            with self.assertRaisesRegex(ValueError, "tree: duplicate key"):
                prepare_assets.build(root)

    def test_check_flags_a_png_without_a_recipe(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            orphan = root / "assets/processed/pilot-01/orphan.png"
            orphan.parent.mkdir(parents=True)
            orphan.write_bytes(b"old output")
            with self.assertRaisesRegex(ValueError, "orphan.png"):
                prepare_assets.check_outputs(root, {})


if __name__ == "__main__":
    unittest.main()
