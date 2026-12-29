"""Why the heading error is wrapped (needs ROS 2, for pose_tools)."""

import math

from competition_motion.pose_tools import wrap_angle

yaw = math.radians(170)  # The robot's heading, in odom
direction = math.radians(-170)  # The direction of the goal, in odom
alpha = direction - yaw
print(round(math.degrees(alpha)))
print(round(math.degrees(wrap_angle(alpha))))
