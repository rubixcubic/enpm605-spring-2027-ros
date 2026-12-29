"""Which names a remapping rule changes (Lecture 10): run with -r chatter:=news."""

import rclpy

rclpy.init()
node = rclpy.create_node(
    'listener', namespace='/lab')
names = ['chatter', '/chatter', 'other/chatter']
for name in names:
    print(name, node.resolve_topic_name(name))
node.destroy_node()
rclpy.shutdown()
