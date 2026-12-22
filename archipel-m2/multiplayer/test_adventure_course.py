"""Regression: the undiscovered treasure on the adventure chart is a valid course."""
import copy
import json
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

import passage
import server

ROOT = Path(__file__).resolve().parent
NOW = 1800000000

with patch('time.time', return_value=NOW), tempfile.TemporaryDirectory() as tmp:
    path = str(Path(tmp) / 'adventure.sqlite')
    db = server.connect(path)
    sim = passage.Simulator()
    try:
        server.initialize(db)
        db.execute("INSERT INTO voyagers(credential) VALUES('fixture')")
        initial = json.loads(subprocess.check_output(
            ['node', 'test_spawn.cjs'], cwd=ROOT, timeout=20))
        initial['playerScene'] = None
        # Reconstitute a saved voyage after recovering the clue, using the
        # actual seeded atlas (including the reef reported by the player).
        world = sim.advance(initial, 0, 0, command=dict(
            kind='atlas', requests=['-3,1']))['world']
        reef = next(p for p in world['chunks']['-3,1'] if p['id'] == '-3,1:1')
        assert reef['name'] == 'Récif des Sables 150' and not reef['port'], reef
        world['ship'].update(x=reef['x'], y=reef['y']+100, target=None)
        world['captain']['skills']['navigation'] = 40
        wreck = dict(id='adventure:last-fanal:wreck', name='Épave du Dernier Fanal',
                     port=False, x=reef['x'], y=reef['y']+100)
        world['adventure'].update(stage='treasure', wreck=wreck, treasure=dict(
            id=reef['id'], name=reef['name'], x=reef['x'], y=reef['y'],
            tile=dict(x=0, y=0), status='buried'))
        assert not world['seen'].get(reef['id'])
        assert not world['cartography']['surveyed'].get(reef['id'])
        db.execute('UPDATE voyagers SET state=? WHERE id=1', (json.dumps(world),))

        def course(state, target_id):
            return sim.advance(copy.deepcopy(state), 0, 0,
                               command=dict(kind='course', id=target_id, x=0, y=0))

        # Non-adventure islands and inactive treasure clues remain subject to
        # the ordinary discovery rule.
        other = next(p for p in world['chunks']['-3,1']
                     if p['id'] != reef['id'] and not p.get('port')
                     and not world['seen'].get(p['id']))
        for state, target_id in [(world, other['id']), (world, 'unknown'), (world, wreck['id'])]:
            rejected = course(state, target_id)
            assert rejected.get('reason') == 'Destination inconnue.', rejected.get('reason')
            assert rejected['world']['ship']['target'] is None
        completed = copy.deepcopy(world)
        completed['adventure']['stage'] = 'completed'
        assert course(completed, reef['id']).get('reason') == 'Destination inconnue.'

        active_wreck = copy.deepcopy(world)
        active_wreck['adventure']['stage'] = 'wreck'
        active_wreck['ship']['y'] += 20
        wreck_course = course(active_wreck, wreck['id'])
        assert not wreck_course.get('reason') and wreck_course['world']['ship']['target']['adventureId'] == wreck['id']
        # The clue does not bypass the navigation skill requirement.
        novice = copy.deepcopy(world)
        novice['captain']['skills']['navigation'] = 15
        denied = course(novice, reef['id'])
        assert denied.get('reason') and denied['world']['ship']['target'] is None
        assert denied['reason'] != 'Destination inconnue.'

        # Submit the named destination through the same sync path as /play.
        # Deliberately wrong request coordinates must not replace the atlas.
        player = db.execute('SELECT * FROM voyagers WHERE id=1').fetchone()
        result = server.synchronize(db, player, dict(
            world=copy.deepcopy(world), order='treasure-course', crewOrders=[],
            helm=dict(kind='course', id=reef['id'], x=0, y=0)), NOW, sim)
        assert not result['notice'], result['notice']
        target = result['world']['ship']['target']
        assert target and target['adventureId'] == reef['id'], target
        assert (target['x'], target['y']) == (reef['x'], reef['y']), target
        assert not result['world']['seen'].get(reef['id'])
        assert db.execute('SELECT 1 FROM passages WHERE captain=1').fetchone()

        # The course must reach the reef even after closing the connection
        # and restarting the server's navigation process.
        db.close()
        sim.close()
        db = server.connect(path)
        sim = passage.Simulator()
        server.initialize(db)
        passage.catch_up(db, 1, NOW+30, sim, reconnect=True)
        arrived = json.loads(db.execute('SELECT state FROM voyagers WHERE id=1').fetchone()[0])
        assert arrived['ship']['target'] is None
        assert (arrived['ship']['x'], arrived['ship']['y']) == (reef['x'], reef['y'])
        assert arrived['seen'][reef['id']] and arrived['cartography']['surveyed'][reef['id']]
        assert arrived['adventure']['stage'] == 'treasure'
        assert not db.execute('SELECT 1 FROM passages WHERE captain=1').fetchone()
    finally:
        db.close()
        sim.close()

print('Adventure treasure course and persistent arrival PASS')
