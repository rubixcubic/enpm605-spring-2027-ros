"""A plan of 0.3 s, one thread: this program shows whether a check is late (Lecture 10)."""

from competition_executors.controller_runs import spin_until_ctrl_c
from competition_executors.robot_controller import RobotController
import rclpy
from rclpy.executors import SingleThreadedExecutor


def main(args=None):
    rclpy.init(args=args)
    node = RobotController(plan_s=0.3)
    executor = SingleThreadedExecutor()
    spin_until_ctrl_c(node, executor)


if __name__ == '__main__':
    main()
