"""The cover of Lecture 9: one line for each section (needs ROS 2 sourced)."""

import os

from ament_index_python.packages import get_package_prefix
import rclpy
from sensor_msgs.msg import BatteryState

rclpy.init()
node = rclpy.create_node('cover')
print(os.environ['ROS_DISTRO'])
print(node.get_fully_qualified_name())
rmw_name = rclpy.get_rmw_implementation_identifier()
print(rmw_name)
got = []
node.create_subscription(BatteryState, 'battery', got.append, 10)
publisher = node.create_publisher(BatteryState, 'battery', 10)
publisher.publish(BatteryState(percentage=0.16))
rclpy.spin_once(node, timeout_sec=5.0)
print(round(got[0].percentage * 100))
topics = sorted(name for name, _ in node.get_topic_names_and_types())
print(len(topics))
print(get_package_prefix('sensor_msgs'))
ticks = []
node.create_timer(0.1, lambda: ticks.append('tick'))
rclpy.spin_once(node, timeout_sec=5.0)
print(ticks)
node.destroy_node()
rclpy.shutdown()
