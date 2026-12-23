"""Advance passages against the persisted ocean clock, with or without connected clients."""
import json
import logging
from pathlib import Path
import subprocess
import threading

import ocean
MAX_STEP = 60.0


class Simulator:
    def __init__(self):
        self.lock = threading.Lock()
        self.process = None

    def close(self):
        with self.lock:
            if self.process:
                self.process.terminate()
                self.process.wait()
                self.process = None

    def advance(self, world, seconds, phase, idle=False, command=None):
        packet = json.dumps(dict(world=world, seconds=seconds, phase=phase, idle=idle, command=command), allow_nan=False)
        with self.lock:
            if not self.process or self.process.poll() is not None:
                self.process = subprocess.Popen(
                    ['node', str(Path(__file__).with_name('navigation.cjs'))],
                    stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                    text=True, encoding='utf-8')
            self.process.stdin.write(packet+'\n')
            self.process.stdin.flush()
            result = json.loads(self.process.stdout.readline())
        if 'error' in result:
            raise ValueError(result['error'])
        return result


def initialize(db, now):
    db.execute("""CREATE TABLE IF NOT EXISTS passages (
        captain INTEGER PRIMARY KEY, checkpoint REAL NOT NULL, phase REAL NOT NULL,
        detached INTEGER NOT NULL)""")
    # Legacy saves have no reliable time of departure. Resume from installation.
    db.execute("""INSERT OR IGNORE INTO passages
        SELECT id, ?, 0, 1 FROM voyagers WHERE state IS NOT NULL
        AND json_type(state,'$.ship.target')='object' AND json_extract(state,'$.playerScene') IS NULL""", (now,))


def clock(db,now):
    row = db.execute("SELECT hour,updated FROM ocean").fetchone()
    offset = now-row['updated']
    return row['hour']+int(offset//ocean.INTERVAL),offset % ocean.INTERVAL


def checkpoint(db, captain, world, data, now):
    if not world['ship'].get('target') or world.get('playerScene') or world['combat']['stage']=='engaged':
        db.execute('DELETE FROM passages WHERE captain=?', (captain,))
        return
    _,phase = clock(db,now)
    db.execute('INSERT OR REPLACE INTO passages VALUES(?,?,?,?)',
               (captain, now, phase, int(data.get('detached') is True)))


def catch_up(db, captain, now, simulator, *, reconnect=False):
    row = db.execute("""SELECT p.*,v.state FROM passages p JOIN voyagers v ON p.captain=v.id
                        WHERE captain=?""",(captain,)).fetchone()
    if not row:
        return False
    elapsed = now-row['checkpoint']
    if elapsed<=0:
        return True
    world = json.loads(row['state'])
    hour,phase = clock(db,row['checkpoint'])
    world['time']=hour
    while elapsed>1e-8 and world['ship'].get('target') and world['combat']['stage']!='engaged':
        step=min(elapsed, MAX_STEP)
        result=simulator.advance(world,step,phase)
        world,phase=result['world'],result['phase']
        elapsed-=step
        if not reconnect:
            break
    ship=world['ship']
    presence=dict(id=captain,discoveries=world['stats']['discoveries'],x=ship['x'],y=ship['y'],scene=None,pos=None,sight=world.get("sight",65))
    # Simulation ticks are not player orders. Keep the last receipt for retries.
    db.execute("UPDATE voyagers SET state=?,presence=? WHERE id=?",
               (json.dumps(world,separators=(',',':')),json.dumps(presence),captain))
    if not ship.get('target') or world['combat']['stage']=='engaged':
        db.execute('DELETE FROM passages WHERE captain=?',(captain,))
    else:
        db.execute('UPDATE passages SET checkpoint=?,phase=? WHERE captain=?',
                   (now-elapsed,phase,captain))
    return True


def maintain(db,captain,now,simulator):
    row=db.execute("""SELECT state FROM voyagers WHERE id=? AND state IS NOT NULL
                      AND NOT EXISTS(SELECT 1 FROM passages WHERE captain=voyagers.id)""",(captain,)).fetchone()
    if not row:
        return
    world=json.loads(row[0])
    hour,phase=clock(db,now)
    if world['time']>=hour:
        return
    if world.get('playerScene') in ocean.PORTS and not world['ship']['construction'].get('order'):
        world['time']=hour
    else:
        world=simulator.advance(world,0,phase,idle=hour)['world']
    db.execute("UPDATE voyagers SET state=? WHERE id=?",(json.dumps(world,separators=(',',':')),captain))


def run_due(db, now, simulator):
    due = db.execute("SELECT captain FROM passages WHERE checkpoint<=?",(now-.5,)).fetchall()
    for row in due:
        try:
            catch_up(db,row[0],now,simulator)
        except (ValueError, KeyError, TypeError, OSError):
            logging.exception("Erreur de navigation du capitaine %s",row[0])

    hour,_=clock(db,now)
    resting=db.execute('''SELECT id FROM voyagers WHERE state IS NOT NULL
        AND json_extract(state,'$.time')<? AND id NOT IN (SELECT captain FROM passages)''',(hour,)).fetchall()
    for row in resting:
        try:
            maintain(db,row[0],now,simulator)
        except (ValueError, KeyError, TypeError, OSError):
            logging.exception("Entretien du capitaine %s",row[0])
