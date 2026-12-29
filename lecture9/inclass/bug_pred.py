import rclpy
from sensor_msgs.msg import BatteryState

rclpy.init()
node = rclpy.create_node('bug')
pub = node.create_publisher(BatteryState, 'battery')
print('created')
