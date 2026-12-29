"""Logs when the robot reaches each goal of its patrol, from /pose (Lecture 9, "On the robot")."""

import math

from geometry_msgs.msg import Point
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

REACHED_M = 0.25  # Chosen for this example
GOALS = [(1.6, 0.5), (-0.55, 1.65), (-2.0, -0.5)]  # The goals of the patrol log, in Gazebo's frame


class GoalWatcher(Node):
    """Counts the poses it receives and logs each goal, in order, when the robot gets there."""

    def __init__(self):
        super().__init__('goal_watcher')
        self._count = 0
        self._next = 0  # Index of the goal the robot drives to now
        self._subscription = self.create_subscription(
            Point, 'pose', self._on_pose, 10)

    def _on_pose(self, msg):
        self._count += 1
        if self._next == len(GOALS):
            return  # Every goal is reached
        goal = GOALS[self._next]
        d = math.dist((msg.x, msg.y), goal)
        if d < REACHED_M:
            self._next += 1
            self.get_logger().info(
                f'Goal {self._next} at pose {self._count}')


def main(args=None):
    rclpy.init(args=args)
    node = GoalWatcher()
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
