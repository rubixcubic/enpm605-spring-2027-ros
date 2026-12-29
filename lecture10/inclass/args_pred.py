"""The name of a node, from the ROS arguments on the command line (Lecture 10)."""

import sys

import rclpy
from rclpy.utilities import remove_ros_args

rclpy.init(args=None)  # Reads sys.argv
node = rclpy.create_node('scout')
print(node.get_fully_qualified_name())
print(remove_ros_args(sys.argv)[1:])
node.destroy_node()
rclpy.shutdown()
