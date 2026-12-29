"""
Where is the recorded robot on the saved map? One pose at a time.

Nav2 drove the robot. For each pose, this program finds its cell and the nearest occupied cell.
"""

from pathlib import Path

from competition_nav.grid_math import inflation_cost, point_to_cell
import numpy as np
from patrol_odom import POSES

MAPS = Path(__file__).resolve().parent.parent / 'competition_nav' / 'maps'
ORIGIN, RES = (-0.974, -2.095), 0.05  # From sandbox.yaml
START = (2.0, 0.5)  # Gazebo's frame to the map frame: the robot's start
INFLATION = (0.1667, 3.0, 0.70)  # Inscribed radius, scaling, radius
NEAR_M = 0.35  # Close to a wall (chosen for this example)


def load_grid():
    """Return the saved map as a grid, the bottom row as row 0."""
    pixels = (MAPS / 'sandbox.pgm').read_bytes().split(b'\n', 3)[3]
    image = np.frombuffer(pixels, dtype=np.uint8).reshape(104, 112)
    p = (255 - image) / 255.0
    grid = np.full(image.shape, -1, dtype=np.int8)
    grid[p > 0.65] = 100
    grid[p < 0.196] = 0
    return grid[::-1]


def main():
    grid = load_grid()
    rows, cols = np.nonzero(grid == 100)  # The occupied cells
    wall_x = ORIGIN[0] + (cols + 0.5) * RES  # Their centers, map frame
    wall_y = ORIGIN[1] + (rows + 0.5) * RES
    near, closest, worst = 0, 0, 0
    for i, (t_s, gx, gy, yaw) in enumerate(POSES):
        x, y = gx + START[0], gy + START[1]
        col, row = point_to_cell(x, y, ORIGIN, RES)
        value = grid[row, col]
        wall_m = np.hypot(wall_x - x, wall_y - y).min()
        cost = inflation_cost(wall_m, *INFLATION)
        if value != 0:
            print(f'Pose {i + 1} is not on a free cell')
        if wall_m < NEAR_M:
            near += 1
            print(f'Pose {i + 1}: {wall_m:.2f} m, cost {cost}')
        if cost > worst:
            worst, closest = cost, i + 1
    print(f'{near} poses within {NEAR_M} m of a wall')
    print(f'Highest cost: {worst}, at pose {closest}')


if __name__ == '__main__':
    main()
