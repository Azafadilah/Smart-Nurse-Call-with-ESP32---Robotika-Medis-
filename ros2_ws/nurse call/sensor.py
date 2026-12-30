import time
import serial
import rclpy
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import String
from .model import parse

def main(stop_event=None):
    rclpy.init()
    node = rclpy.create_node('nurse_input')
    pub = node.create_publisher(String, '/nurse_call', 20)
    port = node.declare_parameter('port', '/dev/ttyUSB0').value
    sim = node.declare_parameter('sim', False).value
    device, retry, tick = None, 0, 0

    def poll():
        nonlocal device, retry, tick
        if sim:
            tick += 1
            value = (1000, 3000, 6000)[(tick // 6 - 1) % 3]
            line = 'SIM:' + str(value) if tick % 6 == 0 else 'SIM'
        else:
            if time.monotonic() < retry:
                return
            try:
                if device is None:
                    device = serial.Serial(port, 115200, timeout=0.05)
                    node.get_logger().info('USB ' + port)
                raw = device.read_until(b'\n', 64)
                if not raw.endswith(b'\n'):
                    return
                line = raw.strip().decode('ascii', errors='replace')
                if line != 'PING' and not line.startswith('CALL:'):
                    return
            except (OSError, serial.SerialException) as exc:
                node.get_logger().warning(str(exc))
                if device:
                    device.close()
                device = None
                retry = time.monotonic() + 2
                return
        if parse(line):
            pub.publish(String(data=line))

    node.create_timer(1.0 if sim else 0.02, poll)
    try:
        if stop_event is None:
            rclpy.spin(node)
        else:
            while rclpy.ok() and not stop_event.is_set():
                rclpy.spin_once(node, timeout_sec=0.2)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if device:
            device.close()
        node.destroy_node()
        rclpy.try_shutdown()
