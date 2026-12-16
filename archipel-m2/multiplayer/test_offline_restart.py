"""Controlled wall time, real M2 SQLite store and Node simulator, no live data."""
import json
from pathlib import Path
import subprocess
import tempfile
import time

import passage
import server


def sync(db, sim, world, now, helm=None):
    row = db.execute("SELECT * FROM voyagers WHERE id=1").fetchone()
    data = dict(order=str(row["revision"]),world=world,helm=helm,crewOrders=[])
    with db:
        return server.synchronize(db,row,data,now,sim)["world"]


with tempfile.TemporaryDirectory() as tmp:
    path = str(Path(tmp)/"world.sqlite")
    sim = passage.Simulator()
    db = server.connect(path)
    try:
        server.initialize(db)
        now = time.time()
        db.execute("INSERT INTO voyagers(credential) VALUES('fixture')")
        initial = json.loads(subprocess.check_output(["node","test_spawn.cjs"],cwd=Path(__file__).parent))
        world = sync(db,sim,initial,now)
        hidden = [p for places in world["chunks"].values() for p in places if not world["seen"].get(p["id"])]
        print("Unseen places in initial snapshot",len(hidden))
        world["playerScene"] = None
        departure = sync(db,sim,world,now,dict(kind="course",x=110,y=126))
        assert departure["ship"]["target"]
        db.commit()
        db.close()
        sim.close()
        db = server.connect(path)
        sim = passage.Simulator()
        server.initialize(db)
        with db:
            passage.run_due(db,now+1,sim)
        mid = json.loads(db.execute("SELECT state FROM voyagers WHERE id=1").fetchone()[0])
        assert mid["ship"]["x"] > departure["ship"]["x"]
        assert mid["ship"]["target"]
        with db:
            passage.catch_up(db,1,now+12,sim,reconnect=True)
        arrival = db.execute("SELECT state FROM voyagers WHERE id=1").fetchone()[0]
        assert not json.loads(arrival)["ship"]["target"]
        assert not db.execute("SELECT 1 FROM passages").fetchone()
        assert not passage.catch_up(db,1,now+12,sim,reconnect=True)
        assert db.execute("SELECT state FROM voyagers WHERE id=1").fetchone()[0] == arrival
        print("Offline restart and reconnect PASS")
    finally:
        db.close()
        sim.close()
