"""Chain two transforms with TF2's buffer, as tf2_echo odom laser does."""

import math

from competition_motion.pose_tools import (quaternion_from_yaw,
                                           yaw_from_quaternion)
from geometry_msgs.msg import TransformStamped
from rclpy.time import Time
from tf2_ros import Buffer


def link(parent, child, x, y, z, yaw_deg):
    """Return the pose of child in parent, as a TransformStamped."""
    t = TransformStamped()
    t.header.frame_id = parent
    t.child_frame_id = child
    t.transform.translation.x = x
    t.transform.translation.y = y
    t.transform.translation.z = z
    r = t.transform.rotation
    r.x, r.y, r.z, r.w = quaternion_from_yaw(math.radians(yaw_deg))
    return t


buffer = Buffer()
buffer.set_transform_static(
    link('odom', 'base_link', 1.960, 0.978, 0.0, 28.34), 'chain_pred')
buffer.set_transform_static(
    link('base_link', 'laser', 0.020, 0.0, 0.131, 180.0), 'chain_pred')
t = buffer.lookup_transform('odom', 'laser', Time())
p = t.transform.translation
yaw = math.degrees(yaw_from_quaternion(t.transform.rotation))
print(f'laser in odom: x={p.x:.3f} y={p.y:.3f} yaw={yaw:.2f}')
