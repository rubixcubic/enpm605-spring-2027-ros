"""Gazebo Harmonic, a Husarion ROSbot in the arena, and RViz2 (Lecture 12)."""

# The robot, its controllers, its state publisher and its odometry filter
# come from rosbot_gazebo, the package of the ROSbot simulation (ENPM702).

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import AnyLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    here = get_package_share_directory('competition_motion')
    rosbot = get_package_share_directory('rosbot_gazebo')
    gui = LaunchConfiguration('gui')
    rviz = LaunchConfiguration('rviz')
    return LaunchDescription([
        DeclareLaunchArgument('gui', default_value='true',
                              description='Open the Gazebo window'),
        DeclareLaunchArgument('rviz', default_value='true',
                              description='Open RViz2'),
        # Gazebo with our world, the ROSbot spawned at (0, 0), its bridge,
        # controllers, state publisher and odometry filter
        IncludeLaunchDescription(
            AnyLaunchDescriptionSource(
                os.path.join(rosbot, 'launch', 'simulation.yaml')),
            launch_arguments={
                'gz_world': os.path.join(here, 'worlds', 'arena.sdf'),
                'gz_headless_mode': PythonExpression(
                    ["'False' if '", gui, "' == 'true' else 'True'"]),
                'robot_model': 'rosbot',
                'rviz': 'False',  # We start our own RViz2 below
                'x': '0.0', 'y': '0.0', 'yaw': '0.0',
            }.items()),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', os.path.join(here, 'rviz', 'arena.rviz')],
             parameters=[{'use_sim_time': True}],
             condition=IfCondition(rviz)),
    ])
