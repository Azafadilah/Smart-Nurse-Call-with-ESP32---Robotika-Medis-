import time
import re
from threading import Lock

def parse(line):
    if line in ('PING', 'SIM'):
        return ('ESP32' if line == 'PING' else 'Simulasi ROS', 0)
    match = re.fullmatch(r'(CALL|SIM):([0-9]{1,10})', line)
    if match and 50 <= int(match[2]) <= 4294967295:
        return ('ESP32' if match[1] == 'CALL' else 'Simulasi ROS', int(match[2]))

def level(ms):
    return 2 if ms > 5000 else 1 if ms >= 2000 else 0

class Desk:
    def __init__(self):
        self.lock = Lock()
        self.rows = []
        self.source = ''
        self.last = 0

    def receive(self, line):
        event = parse(line)
        if not event:
            return
        with self.lock:
            self.source, ms = event
            self.last = time.monotonic()
            if ms:
                self.rows.append(dict(id=len(self.rows)+1, ms=ms, priority=level(ms),
                                      at=time.strftime('%H:%M:%S'), status=0, source=self.source))

    def act(self, number, step):
        with self.lock:
            if 1 <= number <= len(self.rows):
                item = self.rows[number-1]
                if step in (1, 2) and item['status'] == step-1:
                    item['status'] = step
                    return True
            return False

    def snapshot(self):
        with self.lock:
            return dict(source=self.source, online=bool(self.source) and time.monotonic()-self.last < 3.5,
                        rows=[row.copy() for row in self.rows])
