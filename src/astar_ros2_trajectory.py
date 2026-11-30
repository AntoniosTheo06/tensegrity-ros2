"""Obstacle course trajectory used by the ROS 2 A* controller."""

import numpy as np


def _make_square(center, edge_length, num_points=100):
    center = np.asarray(center)
    half = edge_length / 2
    vertices = [
        center + [-half, -half],
        center + [-half, half],
        center + [half, half],
        center + [half, -half],
    ]
    segments = [
        np.linspace(vertices[i], vertices[(i + 1) % 4], int(np.ceil(num_points / 4)))
        for i in range(4)
    ]
    return np.vstack(segments)


starting_point = [0.15, 1.1]
ending_point = [1.7, 0.2]
robot_length = 0.30
edge_length = 0.2
obstacles = [[0.5, 0.3], [0.5, 0.5], [1.1, 0.5], [1.1, 0.4]]

robot_start = np.linspace(
    np.asarray(starting_point) - [0, robot_length / 2],
    np.asarray(starting_point) + [0, robot_length / 2],
    8,
)
robot_end = np.linspace(
    np.asarray(ending_point) - [robot_length / 2, 0],
    np.asarray(ending_point) + [robot_length / 2, 0],
    8,
)
obstacle_trajectory = np.vstack(
    [robot_start, *[_make_square(point, edge_length, 20) for point in obstacles], robot_end]
)
