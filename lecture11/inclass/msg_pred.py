"""Predict what print() shows for a RobotStatus (Lecture 11)."""

from competition_interfaces.msg import RobotStatus

status = RobotStatus(name='scout', battery_pct=8)
if status.battery_pct < 10:
    status.status = RobotStatus.NEEDS_RECHARGE
print(status)
print(status.status == RobotStatus.ACTIVE)
