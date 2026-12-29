"""One node, a timer and a subscription: what rclpy.spin() runs, and in which order (Lecture 9)."""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import BatteryState


class LoopNode(Node):
    """A timer publishes the battery level; the node's own subscription receives it."""

    def __init__(self):
        super().__init__('loop_node')
        self._level = 16  # Percent, as in battery_publisher.py
        self._publisher = self.create_publisher(BatteryState, 'battery', 10)
        self._subscription = self.create_subscription(
            BatteryState, 'battery', self._on_battery, 10)
        self._timer = self.create_timer(0.5, self._on_timer)

    def _on_timer(self):
        self._publisher.publish(BatteryState(percentage=self._level / 100))
        self.get_logger().info(f'Timer: published {self._level}%')
        self._level -= 2

    def _on_battery(self, msg):
        self.get_logger().info(f'Subscription: heard {round(msg.percentage * 100)}%')


def main(args=None):
    rclpy.init(args=args)
    node = LoopNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    except Exception:
        if rclpy.ok():
            raise
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
