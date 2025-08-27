from __future__ import annotations
from typing import Dict, List, Tuple
from heapq import heappush, heappop
from ..utils.grid import Grid, Coord

def manhattan(a: Coord, b: Coord) -> int:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(grid: Grid, start: Coord, goal: Coord, h=manhattan) -> List[Coord]:
    g: Dict[Coord, int] = {start: 0}
    openh: List[Tuple[int, Coord]] = []
    heappush(openh, (0, start))
    came: Dict[Coord, Coord] = {start: start}
    while openh:
        _, u = heappop(openh)
        if u == goal:
            # reconstruct
            path = [goal]
            cur = goal
            while cur != start:
                cur = came[cur]
                path.append(cur)
            path.reverse()
            return path
        for v in grid.neighbors4(u):
            cand = g[u] + 1
            if cand < g.get(v, 10**15):
                g[v] = cand
                came[v] = u
                f = cand + h(v, goal)
                heappush(openh, (f, v))
    return []