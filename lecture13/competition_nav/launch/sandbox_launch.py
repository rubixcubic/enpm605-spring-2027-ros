"""Gazebo Harmonic, a Husarion ROSbot in Nav2's sandbox, and RViz2 (Lecture 13)."""

# Lecture 12's arena_launch.py with another world: the robot, its controllers,
# its state publisher and its odometry filter come from rosbot_gazebo. The
# world's model (the walls and pillars) is turtlebot3_world, from
# nav2_minimal_tb3_sim: that package is here for this model only, not for a
# robot. RViz2 opens Nav2's own settings file, which shows the map, the
# costmaps, and the plan.

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (AppendEnvironmentVariable, DeclareLaunchArgument,
                            IncludeLaunchDescription)
from launch.conditions import IfCondition
from launch.launch_description_sources import AnyLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    here = get_package_share_directory('competition_nav')
    rosbot = get_package_share_directory('rosbot_gazebo')
    tb3 = get_package_share_directory('nav2_minimal_tb3_sim')
    nav2 = get_package_share_directory('nav2_bringup')
    gui = LaunchConfiguration('gui')
    rviz = LaunchConfiguration('rviz')
    return LaunchDescription([
        DeclareLaunchArgument('gui', default_value='true',
                              description='Open the Gazebo window'),
        DeclareLaunchArgument('rviz', default_value='true',
                              description='Open RViz2'),
        # Gazebo finds model://turtlebot3_world in this folder
        AppendEnvironmentVariable('GZ_SIM_RESOURCE_PATH',
                                  os.path.join(tb3, 'models')),
        # Gazebo with our world, the ROSbot spawned at (-2.0, -0.5) facing
        # x, its bridge, controllers, state publisher and odometry filter
        IncludeLaunchDescription(
            AnyLaunchDescriptionSource(
                os.path.join(rosbot, 'launch', 'simulation.yaml')),
            launch_arguments={
                'gz_world': os.path.join(here, 'worlds', 'sandbox.sdf'),
                'gz_headless_mode': PythonExpression(
                    ["'False' if '", gui, "' == 'true' else 'True'"]),
                'robot_model': 'rosbot',
                'rviz': 'False',  # We start our own RViz2 below
                'x': '-2.0', 'y': '-0.5', 'yaw': '0.0',
            }.items()),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', os.path.join(nav2, 'rviz',
                                           'nav2_default_view.rviz')],
             parameters=[{'use_sim_time': True}],
             condition=IfCondition(rviz)),
    ])
