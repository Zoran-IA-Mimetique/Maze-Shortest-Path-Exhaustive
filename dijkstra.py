from __future__ import annotations
from typing import Dict, List, Tuple, Optional
from heapq import heappush, heappop
from ..utils.grid import Grid, Coord

def dijkstra(grid: Grid, start: Coord, goal: Coord, weights: List[List[Optional[int]]]) -> List[Coord]:
    INF = 10**15
    R, C = grid.shape()
    dist = [[INF]*C for _ in range(R)]
    prev: Dict[Coord, Coord] = {}

    dist[start[0]][start[1]] = 0
    hq: List[Tuple[int, Coord]] = [(0, start)]
    while hq:
        d, u = heappop(hq)
        if d != dist[u[0]][u[1]]: 
            continue
        if u == goal:
            break
        for v in grid.neighbors4(u):
            wr, wc = v
            w = weights[wr][wc]
            if w is None:
                continue
            nd = d + w
            if nd < dist[wr][wc]:
                dist[wr][wc] = nd
                prev[v] = u
                heappush(hq, (nd, v))

    if goal not in prev and start != goal:
        return []
    # reconstruct
    path = [goal]
    cur = goal
    while cur != start:
        cur = prev[cur]
        path.append(cur)
    path.reverse()
    return path