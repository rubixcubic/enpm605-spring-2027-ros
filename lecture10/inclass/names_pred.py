"""How a node in a namespace completes four names (Lecture 10)."""

import rclpy

rclpy.init()
node = rclpy.create_node(
    'scan_filter', namespace='/lab/front')
names = ['scan', '/scan', '~/rate', 'diag/status']
for name in names:
    print(name, node.resolve_topic_name(name))
node.destroy_node()
rclpy.shutdown()
