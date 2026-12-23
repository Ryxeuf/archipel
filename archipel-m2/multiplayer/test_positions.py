"""Loopback HTTP test. Uses only a temporary game and its own invitation."""
import http.client,json,subprocess,tempfile,threading,time
import server

def send(path,payload=None):
    client=http.client.HTTPConnection('127.0.0.1',srv.server_port,timeout=10)
    client.request('GET' if payload is None else 'POST',path,
                   None if payload is None else json.dumps(payload),headers)
    response=client.getresponse()
    content=response.read()
    client.close()
    assert response.status==200,(response.status,content[:120])
    if path=='/':
        headers['Cookie']=response.getheader('Set-Cookie').split(';')[0]
        return
    return json.loads(content)

with tempfile.TemporaryDirectory() as tmp:
    srv=server.make_server(('127.0.0.1',0),tmp+'/test.db')
    headers={'Authorization':srv.authorization.decode(),'Content-Type':'application/json'}
    thread=threading.Thread(target=srv.serve_forever)
    thread.start()
    try:
        send('/')
        world=json.loads(subprocess.check_output(['node','test_spawn.cjs']))
        world['playerScene']=None
        world.pop('cells')
        first=send('/api/sync',dict(world=world,order='one',revision=0,fogDelta=True,
                                     helm=dict(kind='course',x=245,y=85)))
        assert first['world']['ship']['target']
        assert 'seed' not in first['world']
        assert set(first['world']['chunks']) == {'0,0'}
        time.sleep(1.7)
        pos=send('/api/positions')
        assert pos['revision']==1 and pos['x']>52 and pos['age'] is not None
        # On this eastbound course the first coast is detected between syncs.
        deadline=time.monotonic()+2
        while pos['discoveries']==first['world']['stats']['discoveries'] and time.monotonic()<deadline:
            time.sleep(.1)
            pos=send('/api/positions')
        assert pos['discoveries']>first['world']['stats']['discoveries'],pos
        assert 'chunks' not in pos and 'seed' not in pos
        print('Initial sync and position sample in JSON bytes:',len(json.dumps(first)),len(json.dumps(pos)))
        world=first['world']
        cells=world.pop('cells')
        packet=dict(world=world,order='two',revision=1,fogDelta=True)
        second=send('/api/sync',packet)
        assert second['newCells'] and 'cells' not in second['world']
        replay=send('/api/sync',packet)
        assert replay['revision']==2 and set(replay['world']['cells'])==set(cells)|set(second['newCells'])
        for receipt in (second, replay):
            w = receipt['world']
            assert 'seed' not in w
            assert all(w['seen'].get(place['id']) for group in w['chunks'].values() for place in group)
        stop=send('/api/sync',dict(world=second['world'],order='stop',revision=2,helm=dict(kind='stop')))
        assert not stop['world']['ship']['target'] and send('/api/positions')['age'] is None
        print('HTTP positions, fog, retry and stop OK')
    finally:
        srv.shutdown()
        thread.join()
        srv.server_close()
