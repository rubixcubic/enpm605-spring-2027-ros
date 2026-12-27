# rosbot_sim

The simulated Husarion ROSbot for ENPM605 (Lecture 12 and the later lectures that drive a robot). It is ENPM702's `rosbot_sim`
folder, copied on 2026-12-23, without ENPM702's own package `gp2_bringup`.

| Folder | What it is | Source |
|---|---|---|
| `rosbot_ros/` | Packages `rosbot_description`, `rosbot_controller`, `rosbot_gazebo`, `rosbot_localization`, `rosbot_utils` | https://github.com/husarion/rosbot_ros (version 0.18.8), through ENPM702's copy (`enpm702-fall-2026-ros/rosbot_sim`), which came from the instructor's `enpm605-spring-2026-ros` copy |
| `husarion_gz_worlds/` | The launch file that starts Gazebo (`gz_sim.launch.py`), Husarion's worlds and models. Lecture 12's launch file needs only the launch file | https://github.com/husarion/panther_ros (`husarion_gz_worlds`), same copies |
| `husarion_components_description/` | Descriptions of the sensors on the robot | https://github.com/husarion/husarion_components_description, same copies |

All of it is third-party code under the Apache License 2.0. Each package keeps its `LICENSE`, and
`husarion_components_description` keeps its `NOTICE.md`. Do not change these files, except as the tables below list.

`gp2_bringup` (ENPM702's launch file, worlds and logical camera) is not here. Lecture 12 starts the ROSbot with its own
launch file, `lecture12/competition_motion/launch/arena_launch.py`, which includes `rosbot_gazebo/launch/simulation.yaml`.

## What the robot looks like to a ROS 2 node

- Commands: `/cmd_vel`, `geometry_msgs/msg/TwistStamped`. The controller stops the robot 0.5 s after the last command
  (`cmd_vel_timeout: 0.5`).
- Odometry: `/odometry/filtered`, `nav_msgs/msg/Odometry`, from an EKF at 20 Hz. The EKF also publishes `odom` to `base_link`.
- Frames: `odom`, `base_link`, `laser` (lidar). There is no `base_footprint`.
- Lidar: `/scan` (3000 beams, 10 Hz) and `/scan_filtered`.

## What was removed, and why

The upstream packages also drive the real robot, a joystick and a MoveIt arm. The simulation uses none of that. ENPM702 removed
it to keep `rosdep install` small, and this copy keeps ENPM702's choice.

Packages removed (by ENPM702):

| Package | Why it is not needed |
|---|---|
| `rosbot` | Meta-package that lists the real robot's packages. |
| `rosbot_bringup` | Starts the real robot (micro-ROS agent). |
| `rosbot_hardware_interfaces` | ros2_control plugins for the real robot's motor board. The simulation uses `gz_ros2_control`. |
| `rosbot_joy` | Joystick teleoperation (needs MoveIt). |
| `rosbot_moveit` | MoveIt configuration for the robot arm of ROSbot XL. |
| `husarion_controllers/` | Only the mecanum drive of ROSbot XL uses them. The ROSbot has a differential drive. |

## Changes inside the kept packages

Made by ENPM702 (kept here as they are):

| Package | Change |
|---|---|
| `rosbot_utils` | Removed the firmware files, the scripts `flash_firmware`, `flash_firmware_uart.py`, `flash_firmware_usb.py` and `utils.py`, and the dependencies `python3-argcomplete`, `python3-ftdi`, `python3-libgpiod`, `python3-pyudev`, `python3-serial`, `python3-sh`, `stm32flash` and `usbutils`. Kept: the laser filter configuration the simulation starts. |
| `rosbot_gazebo` | Removed the `rosbot_joy` include from `launch/spawn_robot.yaml` and the dependency `rosbot_joy`. |
| `rosbot_controller` | Removed the dependencies `husarion_mecanum_drive_controller`, `rosbot_hardware_interfaces`, `rosbot_moveit`, `rosbot_utils` and `udev`. |
| `rosbot_controller` (`config/rosbot/controllers.yaml`) | Set `left_wheel_radius_multiplier` and `right_wheel_radius_multiplier` from 0.95 to 1.0. Husarion's 0.95 comes from measurements on the real robot. The simulated wheel has exactly the radius the controller assumes (0.0425 m), so 0.95 made the odometry 5 % short (ENPM702's test: 2.919 m of odometry against 3.074 m of true travel). The yaw is not affected: it comes from the IMU. |
| `rosbot_description` | Removed the dependency `open_manipulator_description` (ROSbot XL only). |
| `husarion_components_description` | Removed the dependencies `realsense2_description`, `robotiq_description`, `ur_description` and `zed_msgs`. |

Made for ENPM605 (2026-12-23):

| Package | Change |
|---|---|
| `rosbot_utils` (`config/rosbot/config.yaml`) | Line 3: the node name `laser_filter` became `laser_filters`. The launch file `launch/laser_filter.yaml` names the node `laser_filters`, so with the old name the box filter never read its parameters and `/scan_filtered` was a copy of `/scan`. With the new name, `/scan_filtered` differs from `/scan` in 22 of 3000 beams. Those are the beams that hit the robot's own housing (0.05 to 0.09 m, at laser angles about -0.54 to 0.54 rad, 21 to 22 beams in every message). The filter turns them into NaN, and no beam of `/scan_filtered` is under 0.1 m (30 messages checked). `/scan` itself still holds the self-hits. The measurement is in `ENPM605/latex/lectures/L11-rosbot-scan-filter-check.txt` of the Claude repository. |

Consequences: the ROSbot XL model, the `manipulation` configurations and the real robot do not work from this folder. Files that
only they use were left as they are. ENPM702's copy still has the old node name: if you copy files between the two folders, keep
this change.

## Build

`rosdep install --from-paths src --ignore-src` finds nothing missing on a machine with `ros-jazzy-desktop` and `ros-jazzy-ros-gz`
(checked 2026-12-23 with `rosdep check`). Build with `colcon build --symlink-install`.
