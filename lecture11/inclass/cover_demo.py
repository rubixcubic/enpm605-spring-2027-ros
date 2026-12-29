"""The cover of Lecture 11: one line for each section (needs ROS 2)."""

from competition_interfaces.action import DriveToGoal
from competition_interfaces.msg import RobotStatus
from competition_interfaces.srv import AssignTask
import rclpy
from rclpy.qos import QoSProfile

rclpy.init()
node = rclpy.create_node('scout')
node.declare_parameter('max_speed_mps', 2.0)
speed = node.get_parameter('max_speed_mps').value
print(speed)
print(RobotStatus.NEEDS_RECHARGE)
request = AssignTask.Request(task='scan shelf', minutes=3)
print(2 * request.minutes)
goal = DriveToGoal.Goal(distance_m=5.0)
print(goal.distance_m / speed)
profile = QoSProfile(depth=10)
print(profile.reliability.name)
node.destroy_node()
rclpy.shutdown()
