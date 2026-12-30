import sys, pathlib, unittest, threading, json, urllib.request
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'ros2_ws/src/nurse_call'))
from nurse_call.model import Desk, parse, level
from nurse_call.monitor import Handler, ThreadingHTTPServer

class Tests(unittest.TestCase):
    def test_bounds(self):
        self.assertEqual([level(i) for i in [50,1999,2000,5000,5001]], [0,0,1,1,2])
    def test_noise(self):
        for line in ['BOOT','CALL:49','CALL:-1','CALL:4294967296','CALL:abc','']:
            self.assertIsNone(parse(line))
    def test_connection(self):
        d=Desk()
        d.receive('PING')
        self.assertTrue(d.snapshot()['online'])
        self.assertEqual(d.rows,[])
        d.last-=4
        self.assertFalse(d.snapshot()['online'])
    def test_action(self):
        d=Desk()
        d.receive('SIM:650')
        d.receive('CALL:6100')
        self.assertFalse(d.act(2,2))
        self.assertTrue(d.act(2,1))
        self.assertFalse(d.act(2,1))
        self.assertTrue(d.act(2,2))
        self.assertEqual([x['status'] for x in d.rows],[0,2])
    def test_http(self):
        with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
            server.desk=Desk()
            server.desk.receive('CALL:3500')
            threading.Thread(target=server.serve_forever,daemon=True).start()
            url='http://127.0.0.1:%d'%server.server_port
            try:
                with urllib.request.urlopen(url) as r:
                    self.assertIn(b'Smart Nurse Call',r.read())
                for n in (1,2):
                    req=urllib.request.Request(url+'/act/1/'+str(n),method='POST',headers={'X-Nurse':'desk'})
                    with urllib.request.urlopen(req) as r:
                        self.assertEqual(r.status,200)
                    with urllib.request.urlopen(url+'/state') as r:
                        self.assertEqual(json.load(r)['rows'][0]['status'],n)
            finally:
                server.shutdown()

if __name__=='__main__':
    unittest.main(verbosity=2)
