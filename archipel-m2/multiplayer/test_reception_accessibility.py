"""Independent DA-06B reception check."""
from pathlib import Path

html = Path(__file__).with_name("play.html").read_text(encoding="utf-8")
assert html.count('<button id="playJournal" type="button" aria-label="Ouvrir le journal de bord">') == 1, "Missing accessible journal label in play.html"
