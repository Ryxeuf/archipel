"""Controlled wall time, real M2 SQLite store and Node simulator, no live data."""
import json
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

import passage
import server


def sync(db, sim, world, now, helm=None):
    row = db.execute("SELECT * FROM voyagers WHERE id=1").fetchone()
    data = dict(order=str(row["revision"]),world=world,helm=helm,crewOrders=[])
    with db:
        return server.synchronize(db,row,data,now,sim)["world"]


with patch('time.time', return_value=1800000000), tempfile.TemporaryDirectory() as tmp:
    path = str(Path(tmp)/"world.sqlite")
    sim = passage.Simulator()
    db = server.connect(path)
    try:
        server.initialize(db)
        now = 1800000000
        db.execute("INSERT INTO voyagers(credential) VALUES('fixture')")
        initial = json.loads(subprocess.check_output(["node","test_spawn.cjs"],cwd=Path(__file__).parent))
        world = sync(db,sim,initial,now)
        hidden = [p for places in world["chunks"].values() for p in places if not world["seen"].get(p["id"])]
        assert not hidden, hidden
        assert "seed" not in world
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
        arrived=json.loads(arrival)
        assert not arrived["ship"]["target"]
        assert arrived["captain"]==departure["captain"] or arrived["captain"]["id"]==departure["captain"]["id"]
        assert set(departure["seen"])<=set(arrived["seen"])
        assert arrived["ship"]["gold"]==departure["ship"]["gold"]
        assert arrived["ship"]["inv"]["wood"]==departure["ship"]["inv"]["wood"]
        assert not db.execute("SELECT 1 FROM passages").fetchone()
        assert not passage.catch_up(db,1,now+12,sim,reconnect=True)
        assert db.execute("SELECT state FROM voyagers WHERE id=1").fetchone()[0] == arrival
        # Multiple sectors, then one automatic return across several catch-up steps.
        now+=12
        world=arrived
        for _ in range(10):
            world=sync(db,sim,world,now,dict(kind="course",x=world["ship"]["x"]+220,y=126))
            now+=30
            world=sync(db,sim,world,now)
            assert world["ship"]["target"] is None
        assert world["ship"]["x"]>2200
        home=sync(db,sim,world,now,dict(kind="course",id="p0"))
        assert home["ship"]["target"]["portId"]=="p0"
        with db:
            passage.catch_up(db,1,now+600,sim,reconnect=True)
        final=json.loads(db.execute("SELECT state FROM voyagers WHERE id=1").fetchone()[0])
        assert (final["ship"]["x"],final["ship"]["y"],final["ship"]["target"])==(52,85,None)
        assert set(home["seen"])<=set(final["seen"]) and set(home["cells"])<=set(final["cells"])
        assert not db.execute("SELECT 1 FROM passages").fetchone()
        print("Offline restart and long automatic return PASS")
    finally:
        db.close()
        sim.close()
