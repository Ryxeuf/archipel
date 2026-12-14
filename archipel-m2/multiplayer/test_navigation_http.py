import os,tempfile,server,threading,subprocess
with tempfile.TemporaryDirectory() as tmp:
 s=server.make_server(('127.0.0.1',0),tmp+'/db')
 threading.Thread(target=s.serve_forever,daemon=True).start()
 try:subprocess.run(['node','test_client.cjs'],env=dict(os.environ,ORIGIN='http://127.0.0.1:'+str(s.server_port),AUTH=s.authorization.decode()),check=True)
 finally:s.shutdown();s.server_close()
