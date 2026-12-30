import json
import re
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from .model import Desk

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, content, mime='application/json', code=200):
        self.send_response(code)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == '/':
            self.reply(Path(__file__).with_name('index.html').read_bytes(), 'text/html')
        elif self.path == '/state':
            self.reply(json.dumps(self.server.desk.snapshot()).encode())
        else:
            self.send_error(404)

    def do_POST(self):
        m = re.fullmatch(r'/act/([0-9]{1,9})/([12])', self.path)
        if not m or self.headers.get('X-Nurse') != 'desk':
            return self.send_error(400)
        ok = self.server.desk.act(int(m[1]), int(m[2]))
        self.reply(b'{}', code=200 if ok else 409)

def main(stop_event=None):
    import rclpy
    from rclpy.executors import ExternalShutdownException
    from std_msgs.msg import String
    server = ThreadingHTTPServer(('127.0.0.1', 8765), Handler)
    server.desk = Desk()
    rclpy.init()
    node = rclpy.create_node('nurse_monitor')
    node.create_subscription(String, '/nurse_call', lambda msg: server.desk.receive(msg.data), 20)
    Thread(target=server.serve_forever, daemon=True).start()
    node.get_logger().info('Buka http://127.0.0.1:8765/')
    try:
        if stop_event is None:
            rclpy.spin(node)
        else:
            while rclpy.ok() and not stop_event.is_set():
                rclpy.spin_once(node, timeout_sec=0.2)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        server.shutdown()
        server.server_close()
        node.destroy_node()
        rclpy.try_shutdown()
