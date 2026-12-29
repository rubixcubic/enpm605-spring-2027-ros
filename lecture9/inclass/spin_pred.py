import rclpy
from rclpy.node import Node


class HeartbeatNode(Node):
    def __init__(self):
        super().__init__('heartbeat')
        self._count = 0
        self.create_timer(1.0, self._on_timer)

    def _on_timer(self):
        self._count += 1
        self.get_logger().info(f'Heartbeat {self._count}')


def main(args=None):
    rclpy.init(args=args)
    node = HeartbeatNode()
    print('main ends')
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
