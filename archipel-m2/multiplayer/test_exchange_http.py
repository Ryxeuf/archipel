"""One shared lot, two buyers, retry and resume through the local /play routes."""
import http.client
import json
from pathlib import Path
import subprocess
import tempfile
import threading

from dev import PlayHandler
import server


def request(path, cookie="", payload=None, expected=200):
    con = http.client.HTTPConnection("127.0.0.1", world.server_port, timeout=10)
    try:
        body = json.dumps(payload) if payload is not None else None
        con.request("POST" if body else "GET", "/play" + path, body,
                    {"Cookie": cookie, "Content-Type": "application/json"})
        response = con.getresponse()
        data = response.read()
        assert response.status == expected, (path, response.status, data[:150])
        if not path:
            return response.getheader("Set-Cookie").split(";")[0]
        return json.loads(data)
    finally:
        con.close()


def sync(cookie, order, previous=None, **extra):
    packet = dict(order=order, revision=previous["revision"] if previous else 0,
                  world=previous["world"] if previous else initial, **extra)
    return request("/api/sync", cookie, packet)


def balance(state):
    ship = state["ship"]
    return ship["gold"], ship["inv"]["food"]


with tempfile.TemporaryDirectory() as tmp:
    initial = json.loads(subprocess.check_output(
        ["node", "test_spawn.cjs"], cwd=Path(__file__).parent, timeout=10))
    with server.make_server(("127.0.0.1", 0), str(Path(tmp) / "world.sqlite")) as world:
        world.RequestHandlerClass = PlayHandler
        thread = threading.Thread(target=world.serve_forever)
        thread.start()
        try:
            seller, buyer, other = (request("") for _ in range(3))
            listing = sync(seller, "list", exchange=dict(action="list", price=25))
            assert balance(listing["world"]) == (120, 13)
            first, second = sync(buyer, "start"), sync(other, "start")
            offer, = first["settlement"]["book"]
            assert second["settlement"]["book"] == [offer]
            purchase = dict(action="buy", id=offer["id"])
            paid = sync(buyer, "buy", first, exchange=purchase)
            assert balance(paid["world"]) == (95, 23)
            assert sync(buyer, "buy", first, exchange=purchase) == paid
            refused = sync(other, "buy", second, exchange=purchase)
            assert refused["settlement"]["notice"] and not refused["settlement"]["book"]
            assert balance(refused["world"]) == (120, 18)
            credit = sync(seller, "collect", listing)
            assert credit["settlement"]["gold"] == 25
            assert sync(seller, "next", credit)["settlement"]["gold"] == 0
            for cookie, expected in ((seller, (145, 13)), (buyer, (95, 23)), (other, (120, 18))):
                saved = request("/api/resume", cookie)
                assert balance(json.loads(saved["state"])) == expected
            request("/api/sync", buyer, dict(order="old", revision=paid["revision"],
                                             world=paid["world"]), expected=409)
            print("Shared lot, retry, settlement and resume PASS")
        finally:
            world.shutdown()
            thread.join()
