from __future__ import annotations
from typing import List, Tuple
from .utils.grid import Grid, Coord

def plot(grid: Grid, path: List[Coord]) -> None:
    try:
        import matplotlib.pyplot as plt
        import numpy as np
    except Exception as e:
        raise RuntimeError("matplotlib/numpy requis pour la visualisation") from e

    R, C = grid.shape()
    M = np.zeros((R, C))
    for r in range(R):
        for c in range(C):
            M[r, c] = 1 if grid.rows[r][c] == grid.wall else 0
    plt.imshow(M, interpolation="nearest")
    if path:
        pr, pc = zip(*path)
        plt.plot(pc, pr, linewidth=2)
        plt.scatter([pc[0]],[pr[0]], marker="o")  # start
        plt.scatter([pc[-1]],[pr[-1]], marker="x")  # goal
    plt.gca().invert_yaxis()
    plt.title(f"Path length: {len(path)}")
    plt.show()