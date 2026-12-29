"""Go to a goal of the recorded patrol, with feedback (Lecture 11)."""

import math
import queue

from competition_executors.controller_runs import spin_until_ctrl_c
from geometry_msgs.msg import Point
from patrol_interfaces.action import GoToGoal
import rclpy
from rclpy.action import ActionServer
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

REACHED_M = 0.25  # Chosen for this example


class GoalServer(Node):
    """Reads the poses pose_replay.py publishes, one for each step."""

    def __init__(self):
        super().__init__('goal_server')
        self._poses = queue.Queue()  # A pose waits until a goal reads it
        self._count = 0
        self._subscription = self.create_subscription(
            Point, 'pose', self._poses.put, 500)  # Deep: no pose is lost
        self._server = ActionServer(self, GoToGoal, 'go_to_goal', self._go)

    def _go(self, goal_handle):
        goal = (goal_handle.request.x, goal_handle.request.y)
        self.get_logger().info(f'Goal accepted: {goal}')
        while True:
            pose = self._poses.get()  # Waits for the next pose
            self._count += 1
            d = math.dist((pose.x, pose.y), goal)
            if d < REACHED_M:
                break
            feedback = GoToGoal.Feedback(distance_remaining_m=d)
            goal_handle.publish_feedback(feedback)
        goal_handle.succeed()
        self.get_logger().info(f'Reached at pose {self._count}')
        return GoToGoal.Result(pose_number=self._count)


def main(args=None):
    rclpy.init(args=args)
    spin_until_ctrl_c(GoalServer(), MultiThreadedExecutor(num_threads=2))


if __name__ == '__main__':
    main()
