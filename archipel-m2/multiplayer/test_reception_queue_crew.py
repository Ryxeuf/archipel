"""Independent DA-06C crew reception."""
from pathlib import Path

html = Path(__file__).with_name("play.html").read_text(encoding="utf-8")
assert html.count("<button id=\"playCrew\" type=\"button\" aria-label=\"Ouvrir le menu Équipage\">") == 1, "Missing DA06C crew accessible label"
