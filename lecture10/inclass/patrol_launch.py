"""Lecture 9's pose replay and goal watcher, started by one launch file (Lecture 10)."""

from pathlib import Path

from launch import LaunchDescription
from launch_ros.actions import Node

LECTURE_9 = Path(__file__).resolve().parents[2] / 'lecture9' / 'inclass'


def generate_launch_description():
    replay = Node(executable='python3', namespace='robot1',
                  arguments=[str(LECTURE_9 / 'pose_replay.py')])
    watcher = Node(executable='python3', name='watcher',
                   arguments=[str(LECTURE_9 / 'goal_watcher.py')],
                   remappings=[('pose', '/robot1/pose')])
    return LaunchDescription([watcher, replay])
