from __future__ import annotations
from collections import deque
from typing import Dict, List, Tuple
from ..utils.grid import Grid, Coord

def reconstruct(came_from: Dict[Coord, Coord], start: Coord, goal: Coord) -> List[Coord]:
    if goal not in came_from:
        return []
    path = [goal]
    cur = goal
    while cur != start:
        cur = came_from[cur]
        path.append(cur)
    path.reverse()
    return path

def bfs_shortest_path(grid: Grid, start: Coord, goal: Coord) -> List[Coord]:
    q = deque([start])
    came_from: Dict[Coord, Coord] = {start: start}
    while q:
        p = q.popleft()
        if p == goal: break
        for n in grid.neighbors4(p):
            if n not in came_from:
                came_from[n] = p
                q.append(n)
    return reconstruct(came_from, start, goal)