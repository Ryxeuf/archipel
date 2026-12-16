"""Independent DA-06C menu reception."""
from pathlib import Path

html = Path(__file__).with_name("play.html").read_text(encoding="utf-8")
assert html.count("<button id=\"playMenu\" type=\"button\" aria-label=\"Ouvrir le menu du jeu\">") == 1, "Missing DA06C menu accessible label"
