"""
Replay the recorded patrol into the lecture's TF2 controller.

Nav2 drove the robot, not this controller: for each pose the node only says what it would command.
"""

import math

from competition_frames.tf_go_to_goal import TfGoToGoal
from competition_motion.go_to_goal import GoToGoal
from competition_motion.pose_tools import quaternion_from_yaw
from geometry_msgs.msg import TransformStamped, TwistStamped
from nav_msgs.msg import Odometry
from patrol_odom import POSES
import rclpy
from rclpy.parameter import Parameter
from rclpy.time import Time

GOALS = [(1.6, 0.5), (-0.55, 1.65), (-2.0, -0.5)]  # Gazebo's frame
REACHED_M = 0.25  # A goal counts as reached within this distance (chosen)


def frame(parent, child, x, y, yaw, t_s):
    """Return the pose of child in parent, stamped t_s seconds."""
    t = TransformStamped()
    t.header.stamp = Time(seconds=t_s + 1.0).to_msg()
    t.header.frame_id = parent
    t.child_frame_id = child
    t.transform.translation.x = x
    t.transform.translation.y = y
    r = t.transform.rotation
    r.x, r.y, r.z, r.w = quaternion_from_yaw(yaw)
    return t


def main(args=None):
    rclpy.init(args=args)
    tf_node = TfGoToGoal()  # Asks TF2 where the goal is
    odom_node = GoToGoal()  # Reads the pose from odometry, to compare
    probe = rclpy.create_node('cmd_probe')
    received = []
    probe.create_subscription(TwistStamped, 'cmd_vel', received.append, 10)
    while tf_node._cmd.get_subscription_count() == 0:
        rclpy.spin_once(probe, timeout_sec=0.1)
    goal, sent, worst, turning, commands = 0, -1, 0.0, 0, 0
    for i, (t_s, x, y, yaw) in enumerate(POSES):
        while goal < len(GOALS) and math.dist((x, y), GOALS[goal]) < REACHED_M:
            goal += 1
            print(f'Goal {goal} reached at pose {i + 1}')
        if goal == len(GOALS):
            continue  # Nothing left to drive to
        gx, gy = GOALS[goal]
        tf_node._buffer.set_transform(
            frame('odom', 'base_link', x, y, yaw, t_s), 'drive_replay')
        if goal != sent:  # A new goal: a new frame, and a new parameter
            sent = goal
            tf_node._buffer.set_transform_static(
                frame('odom', 'goal', gx, gy, 0.0, 0.0), 'drive_replay')
            odom_node.set_parameters([Parameter('goal_x', value=gx),
                                      Parameter('goal_y', value=gy)])
        msg = Odometry()
        msg.pose.pose.position.x = x
        msg.pose.pose.position.y = y
        r = msg.pose.pose.orientation
        r.x, r.y, r.z, r.w = quaternion_from_yaw(yaw)
        odom_node._on_odom(msg)
        rho_odom, alpha_odom = odom_node.errors()
        before = len(received)
        tf_node._control()  # What the timer calls, ten times a second
        while len(received) == before:
            rclpy.spin_once(probe, timeout_sec=0.1)
        rho, alpha = tf_node.errors()
        worst = max(worst, abs(rho - rho_odom), abs(alpha - alpha_odom))
        commands += 1
        turning += received[-1].twist.linear.x == 0.0
    print(f'{commands} commands, {turning} of them turn in place')
    print(f'TF2 and odometry agree to 1e-9: {worst < 1e-9}')
    tf_node.destroy_node()
    odom_node.destroy_node()
    probe.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
