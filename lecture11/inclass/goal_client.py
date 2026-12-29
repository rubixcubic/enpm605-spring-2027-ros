"""Send the three goals of the patrol, one after the other (Lecture 11)."""

from patrol_interfaces.action import GoToGoal
import rclpy
from rclpy.action import ActionClient
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

# The goals of the patrol log, in Gazebo's frame
GOALS = [(1.6, 0.5), (-0.55, 1.65), (-2.0, -0.5)]


class GoalClient(Node):
    """Sends a goal, waits for its result, then sends the next one."""

    def __init__(self):
        super().__init__('goal_client')
        self._next = 0
        self._client = ActionClient(self, GoToGoal, 'go_to_goal')
        self._client.wait_for_server()
        self._send_next()

    def _send_next(self):
        x, y = GOALS[self._next]
        self._next += 1
        future = self._client.send_goal_async(GoToGoal.Goal(x=x, y=y))
        future.add_done_callback(self._on_goal_response)

    def _on_goal_response(self, future):
        result_future = future.result().get_result_async()
        result_future.add_done_callback(self._on_result)

    def _on_result(self, future):
        pose_number = future.result().result.pose_number
        self.get_logger().info(
            f'Goal {self._next} reached at pose {pose_number}')
        if self._next == len(GOALS):
            rclpy.shutdown()  # Ends spin(): the patrol is over
        else:
            self._send_next()


def main(args=None):
    rclpy.init(args=args)
    node = GoalClient()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    except Exception:  # Ctrl+C can also end spin() with an RCLError
        if rclpy.ok():  # ROS 2 still running: a real error
            raise
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
