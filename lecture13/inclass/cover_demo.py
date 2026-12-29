"""The cover of Lecture 13: one line for each section (needs ROS 2, for grid_math)."""

import math
from pathlib import Path

from action_msgs.msg import GoalStatus
from competition_nav.grid_math import inflation_cost, point_to_cell
import numpy as np

MAPS = Path(__file__).resolve().parent.parent / 'competition_nav' / 'maps'
pixels = (MAPS / 'sandbox.pgm').read_bytes().split(b'\n', 3)[3]
image = np.frombuffer(pixels, dtype=np.uint8).reshape(104, 112)
p = (255 - image) / 255.0
grid = np.full(image.shape, -1, dtype=np.int8)
grid[p > 0.65] = 100
grid[p < 0.196] = 0
MAP = ((-0.974, -2.095), 0.05)  # The origin and the cell width
COST = (0.1667, 3.0, 0.70)  # Inscribed radius, scaling, inflation radius
CHAIN = ['map', 'odom', 'base_link']
CODES = {204: 'GOAL_OUTSIDE_MAP', 208: 'NO_VALID_PATH'}
STATUS = {GoalStatus.STATUS_SUCCEEDED: 'SUCCEEDED'}

print(point_to_cell(3.39, 0.97, *MAP))
print(' -> '.join(CHAIN))
print(np.count_nonzero(grid >= 0))
print(round((255 - 205) / 255, 5))
print(f'{2 * 0.5 ** 10:.1%}')
print(inflation_cost(0.40, *COST))
print(round(math.hypot(3.6, 1.0), 2))
print(CODES[208])
print(STATUS[4])
