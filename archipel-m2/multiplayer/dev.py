"""Serve an isolated M2 world on loopback with the browser's /play prefix."""
from pathlib import Path
import tempfile

import server


class PlayHandler(server.Handler):
    # Reproduce the local /play path prefix. Authentication stays with M2.
    def do_GET(self):
        if self.path == "/play" or self.path.startswith(("/play/", "/play?")):
            self.path = self.path[5:] or "/"
            if self.path.startswith("?"):
                self.path = "/" + self.path
        super().do_GET()

    def do_POST(self):
        if self.path == "/play/api/sync":
            self.path = "/api/sync"
        super().do_POST()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="archipel-") as tmp:
        with server.make_server(("127.0.0.1", 8080), str(Path(tmp) / "world.sqlite")) as world:
            world.RequestHandlerClass = PlayHandler
            print("http://127.0.0.1:8080/play · monde temporaire supprimé à l’arrêt", flush=True)
            try:
                world.serve_forever()
            except KeyboardInterrupt:
                pass
