"""Run from multiplayer/ with python -B test_atlas.py and Node installed."""
import json
import subprocess
import tempfile
import time
import server
import passage

spawn=subprocess.check_output(['node','test_spawn.cjs'])
now=time.time()
sim=passage.Simulator()

def sync(pid,w,*actions,helm=None):
    row=db.execute('SELECT * FROM voyagers WHERE id=?',(pid,)).fetchone()
    data=dict(order=str(row['revision']),world=w,helm=helm,
              crewOrders=[dict(action=a[0],args=a[1:]) for a in actions])
    db.execute('BEGIN IMMEDIATE')
    try:
        result=server.synchronize(db,row,data,now,sim)
        db.commit()
    except Exception:
        db.rollback()
        raise
    assert not result['notice'],result['notice']
    return result['world']

def check():
    global now
    for pid in (1,2):
        db.execute('INSERT INTO voyagers(credential) VALUES(?)',(str(pid),))
    a=json.loads(spawn)
    a['seen']['fake']=True
    a['chunks']['0,0'][0]['x']=999
    a['local']['p0']=[]
    a['cells']['999,999']=1
    a=sync(1,a)
    b=sync(2,json.loads(spawn))
    assert a['chunks']==b['chunks'] and len(a['local']['p0'])==49
    assert '999,999' not in a['cells'] and 'fake' not in a['seen']
    a['cartography']['surveyed']['i1']=True
    a['ship']['inv']['wood']=500
    a=sync(1,a,['sellCharts'],['buyChart','i2'],['buyChart','i0'])
    assert a['ship']['gold']==102 and a['ship']['inv']['wood']==4
    assert a['cartography']['purchased']=={'i0':True}
    assert [p['id'] for p in a['chunks']['0,0']]==['p0','i0']
    assert [p['id'] for p in b['chunks']['0,0']]==['p0']
    assert a['cells']==b['cells'] and 'i0' not in a['local']
    assert 'i0' not in a['cartography']['surveyed'] and 'i0' not in b['seen']
    for pid,w in enumerate((a,b),1):
        w['playerScene']=None
        sync(pid,w,helm=dict(kind='course',x=110,y=126))
    now+=12
    passage.run_due(db,now,sim)
    a,b=[json.loads(r[0]) for r in db.execute('SELECT state FROM voyagers ORDER BY id')]
    for pid,w in enumerate((a,b),1):
        assert w['cartography']['surveyed']['i0'] and not w['ship']['target']
        w['playerScene']='i0'
        w['playerLocalPos']=dict(x=0,y=0)
    a,b=sync(1,a),sync(2,b)
    assert a['local']==b['local']
    tree=next(c for c in a['local']['i0'] if c['kind']=='tree')
    for w in (a,b):
        w['playerLocalPos']=dict(x=tree['x'],y=tree['y'])
    tree['qty']=999
    a=sync(1,a,['harvest'],['harvest'])
    b=sync(2,b,['harvest'],['harvest'])
    assert a['ship']['inv']['wood']+b['ship']['inv']['wood']==11
    assert next(c for c in b['local']['i0'] if c['kind']=='tree')['qty']==0
    a['playerLocalPos']=dict(x=5,y=4)
    a=sync(1,a,['harvest'])
    assert a['quest']==1
    a['playerScene']=None
    a=sync(1,a,helm=dict(kind='course',id='p0'))
    now+=12
    passage.run_due(db,now,sim)
    a=sync(1,a,['sellCharts'],['sellCharts'],['report'],['report'])
    assert a['ship']['gold']==102+12+65 and a['quest']==2
    a['playerDeck']=True
    a['ship']['deckPosition']=dict(x=7,y=2)
    wood=a['ship']['inv']['wood']
    a=sync(1,a,['craftPart','planks'],['recyclePart','planks'])
    assert a['ship']['inv']['wood']==wood-1 and not a['ship']['inv']['planks']
    a=sync(1,a,['upgrade','lookout'])
    assert a['ship']['upgrades']['lookout']==1
    a['playerScene']='p0'
    a['playerLocalPos']=dict(x=6,y=3)
    try:
        sync(1,a,['harvest'])
    except server.Conflict:
        pass
    else:
        raise AssertionError('rock accepted')
    print('Atlas OK')

with tempfile.TemporaryDirectory() as tmp:
    db=server.connect(tmp+'/world')
    try:
        server.initialize(db)
        check()
    finally:
        sim.close()
        db.close()
