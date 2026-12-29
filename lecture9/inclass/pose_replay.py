"""Publishes the recorded poses of the ROSbot's patrol on /pose (Lecture 9, "On the robot")."""

from geometry_msgs.msg import Point
# The recorded poses: patrol_feed.py, beside this file
from patrol_feed import POSES
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class PoseReplay(Node):
    """Publishes one recorded pose for each timer call, once a subscriber is there."""

    def __init__(self):
        super().__init__('pose_replay')
        self._next = 0
        self._publisher = self.create_publisher(Point, 'pose', 10)
        # 50 poses per second, chosen for this example: the replay takes 8.4 s
        self._timer = self.create_timer(0.02, self._publish_pose)

    def _publish_pose(self):
        if self._publisher.get_subscription_count() == 0:
            return  # Wait for the subscriber, so that it gets every pose
        if self._next == len(POSES):
            self._timer.cancel()
            self.get_logger().info(f'Published {len(POSES)} poses')
            return
        _, x, y = POSES[self._next]
        self._publisher.publish(Point(x=x, y=y))
        self._next += 1


def main(args=None):
    rclpy.init(args=args)
    node = PoseReplay()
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
