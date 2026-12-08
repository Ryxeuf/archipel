#!/usr/bin/env python3
"""Regenerate the inline source sections of the standalone prototype or verify them."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {
    "pilot-assets": (("assets.generated.js",), "/*", "*/"),
    "maritime-style": (("maritime.css", "economy.css", "capabilities.css", "adventures.css", "combat.css", "construction.css", "activities.css"), "/*", "*/"),
    "maritime-dialogs": (("maritime.html", "economy.html", "adventures.html", "combat.html", "construction.html"), "<!--", "-->"),
    "maritime-script": (("capabilities.js", "weather.js", "progression.js", "training.js", "navigation-controls.js", "ship-hour.js", "missions.js", "adventures.js", "combat.js", "construction.js", "voyages.js", "maritime-ui.js", "economy.js", "economy-ui.js", "capabilities-ui.js", "adventures-ui.js", "combat-ui.js", "construction-ui.js", "activities-ui.js", "save-recovery.js"), "/*", "*/"),
}


def render(html):
    for name, (files, start, end) in SECTIONS.items():
        opening = f"{start} BEGIN {name} {end}"
        closing = f"{start} END {name} {end}"
        names = (files,) if isinstance(files, str) else files
        source = "\n\n".join((ROOT / "src" / file).read_text().rstrip() for file in names)
        section = re.escape(opening) + r".*?" + re.escape(closing)
        html, count = re.subn(section, lambda _: f"{opening}\n{source}\n{closing}", html, flags=re.DOTALL)
        if count != 1:
            raise ValueError(f"{name}: expected one section, found {count}")
    return html


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify that index.html matches the source sections.")
    args = parser.parse_args()
    file = ROOT / "index.html"
    original = file.read_text()
    generated = render(original)
    if args.check:
        if original != generated:
            parser.exit(1, "index.html is out of sync. Run python3 tools/embed.py.\n")
        print("Source sections match index.html.")
    else:
        file.write_text(generated)
