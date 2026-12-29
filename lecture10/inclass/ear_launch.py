"""A listener with a name, a namespace, and a remapping (Lecture 10)."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    ear = Node(
        package='demo_nodes_py',
        executable='listener',
        name='ear',
        namespace='lab',
        remappings=[('chatter', '/news')],
    )
    return LaunchDescription([ear])
