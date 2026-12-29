"""Two groups, but one thread: this program shows whether the check still waits (Lecture 10)."""

from competition_executors.controller_runs import spin_until_ctrl_c
from competition_executors.robot_controller import RobotController
import rclpy
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from rclpy.executors import SingleThreadedExecutor


def main(args=None):
    rclpy.init(args=args)
    plan = MutuallyExclusiveCallbackGroup()
    check = MutuallyExclusiveCallbackGroup()
    node = RobotController(
        plan_group=plan, check_group=check)
    executor = SingleThreadedExecutor()
    spin_until_ctrl_c(node, executor)


if __name__ == '__main__':
    main()
