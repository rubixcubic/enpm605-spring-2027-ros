"""The main() of heartbeat_node.py with a print in each place it can pass (Lecture 9)."""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class HeartbeatNode(Node):
    def __init__(self):
        super().__init__('heartbeat')
        self._count = 0
        self._timer = self.create_timer(1.0, self._on_timer)

    def _on_timer(self):
        self._count += 1
        self.get_logger().info(f'Heartbeat {self._count}')


def main(args=None):
    rclpy.init(args=args)
    node = HeartbeatNode()
    try:
        rclpy.spin(node)  # Runs callbacks until Ctrl+C
    except (KeyboardInterrupt, ExternalShutdownException):
        print('first except: Ctrl+C', flush=True)
    except Exception:
        print('second except', flush=True)
        if rclpy.ok():
            raise
    finally:
        print('finally: destroy_node, try_shutdown', flush=True)
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
