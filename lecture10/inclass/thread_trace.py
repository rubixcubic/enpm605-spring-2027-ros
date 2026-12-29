"""
Which thread runs which callback (Lecture 10): python3 thread_trace.py NAME.

NAME is an entry point of competition_executors: single_threaded, multi_threaded, two_groups,
slow_plan or reentrant_plan. The controller is made as in controller_runs.py; only _plan and
_check_safety are wrapped, to write one line for each call: callback, thread (T1, T2, ... in the
order the threads first run a callback), start and end in seconds since the node was made.
The program sends itself Ctrl+C (SIGINT) after 4.6 s.
"""

import os
import signal
import sys
import threading
import time

from competition_executors.controller_runs import (
    spin_until_ctrl_c, THREADS)
from competition_executors.robot_controller import RobotController
import rclpy
from rclpy.callback_groups import (
    MutuallyExclusiveCallbackGroup, ReentrantCallbackGroup)
from rclpy.executors import MultiThreadedExecutor, SingleThreadedExecutor

CONFIGS = {
    'single_threaded': (SingleThreadedExecutor, {}),
    'multi_threaded': (MultiThreadedExecutor, {}),
    'two_groups': (MultiThreadedExecutor, {
        'plan_group': MutuallyExclusiveCallbackGroup,
        'check_group': MutuallyExclusiveCallbackGroup}),
    'slow_plan': (MultiThreadedExecutor, {
        'plan_s': 1.5,
        'plan_group': MutuallyExclusiveCallbackGroup,
        'check_group': MutuallyExclusiveCallbackGroup}),
    'reentrant_plan': (MultiThreadedExecutor, {
        'plan_s': 1.5,
        'plan_group': ReentrantCallbackGroup,
        'check_group': MutuallyExclusiveCallbackGroup}),
}
STOP_S = 4.6
calls = []
lock = threading.Lock()
threads = {}


class TracedController(RobotController):
    """The controller of the lecture, with each callback timed."""

    def _traced(self, name, callback):
        start = time.monotonic() - self._t0
        with lock:
            ident = threading.get_ident()
            thread = threads.setdefault(ident, f'T{len(threads) + 1}')
        callback()
        end = time.monotonic() - self._t0
        with lock:
            calls.append((name, thread, start, end))

    def _plan(self):
        self._traced('plan', super()._plan)

    def _check_safety(self):
        self._traced('check', super()._check_safety)


def main():
    name = sys.argv[1]
    executor_class, options = CONFIGS[name]
    rclpy.init(args=[])
    node = TracedController(**{k: v() if callable(v) else v
                               for k, v in options.items()})
    if executor_class is MultiThreadedExecutor:
        executor = executor_class(num_threads=THREADS)
    else:
        executor = executor_class()
    # Ctrl+C after 4.6 s, as the lecture stops its controllers
    threading.Timer(STOP_S, os.kill, (os.getpid(), signal.SIGINT)).start()
    spin_until_ctrl_c(node, executor)
    for callback, thread, start, end in sorted(calls, key=lambda c: c[2]):
        print(f'{callback} {thread} {start:.3f} {end:.3f}')


if __name__ == '__main__':
    main()
