"""Independent DA-06C missions reception."""
from pathlib import Path

html = Path(__file__).with_name("play.html").read_text(encoding="utf-8")
assert html.count("<button id=\"playMissions\" type=\"button\" aria-label=\"Ouvrir le menu Missions\">") == 1, "Missing DA06C missions accessible label"
