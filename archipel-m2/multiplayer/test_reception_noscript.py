"""Independent DA-06 check for the French /play fallback."""
from pathlib import Path

html = Path(__file__).with_name("play.html").read_text(encoding="utf-8")
body = html.split('<body data-mode="play">', 1)
if len(body) != 2:
    raise RuntimeError("Unexpected play body")
notice = "<noscript>Activez JavaScript pour jouer, puis rechargez cette page.</noscript>"
assert body[1].lstrip().startswith(notice), "Missing JavaScript fallback in play.html"
