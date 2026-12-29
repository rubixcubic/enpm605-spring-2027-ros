"""The cover of Lecture 10: one line for each section (needs ROS 2 sourced)."""

import threading

from launch import LaunchContext, LaunchDescription
from launch.conditions import IfCondition
from launch_ros.actions import Node
import rclpy
from rclpy.executors import SingleThreadedExecutor

rclpy.init(args=['--ros-args', '-r', '__node:=scout_1', '-r', '__ns:=/robot1',
                 '-r', 'battery:=/robot2/battery'])
node = rclpy.create_node('scout')
print(node.get_name())
print(node.get_namespace())
print(node.resolve_topic_name('battery'))
launch = LaunchDescription([Node(package='demo_nodes_py', executable='talker')])
print(len(launch.entities))
run_it = IfCondition('true').evaluate(LaunchContext())
print(run_it)
threads = []
node.create_timer(0.1, lambda: threads.append(threading.current_thread().name))
executor = SingleThreadedExecutor()
executor.add_node(node)
executor.spin_once(timeout_sec=5.0)
print(threads)
group = node.default_callback_group
print(type(group).__name__)
node.destroy_node()
rclpy.shutdown()
