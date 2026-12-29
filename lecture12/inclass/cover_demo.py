"""The cover of Lecture 12: one line for each section (needs ROS 2)."""

import math

from competition_motion.go_to_goal import clamp
from competition_motion.pose_tools import quaternion_from_yaw
from geometry_msgs.msg import TransformStamped, TwistStamped
from rclpy.time import Time
from tf2_ros import Buffer

x, y, z, w = quaternion_from_yaw(math.pi / 2)
print(round(z, 3))
cmd = TwistStamped()
cmd.twist.linear.x = 0.2
print(cmd.twist.linear.x)
v, omega, half_l, r = 0.2, 0.5, 0.12648, 0.0425
print(round((v + omega * half_l) / r, 3))
x_odom = 0.0 + v * 0.05 * math.cos(0.0)
print(round(x_odom, 3))
print(clamp(0.5 * math.hypot(2.0, 1.0), 0.3))
yaw = math.radians(28.34)
print(round(1.960 + 0.020 * math.cos(yaw), 3))
goal = TransformStamped()
goal.header.frame_id = 'odom'
goal.child_frame_id = 'goal'
goal.transform.translation.x = 2.0
goal.transform.rotation.w = 1.0
base = TransformStamped()
base.header.frame_id = 'odom'
base.child_frame_id = 'base_link'
base.transform.rotation.w = 1.0
buffer = Buffer()
buffer.set_transform_static(goal, 'cover')
buffer.set_transform_static(base, 'cover')
t = buffer.lookup_transform('base_link', 'goal', Time())
print(t.transform.translation.x)
