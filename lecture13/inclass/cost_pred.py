"""Four costs from Nav2's inflation formula (needs ROS 2, for grid_math)."""

from competition_nav.grid_math import inflation_cost

COST = (0.1667, 3.0, 0.70)  # r, k, R

for d in (0.0, 0.10, 0.30, 0.60):
    cost = inflation_cost(d, *COST)
    print(f'{d:.2f} m: cost {cost}')
