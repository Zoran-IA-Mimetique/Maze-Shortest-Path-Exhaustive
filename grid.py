from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple, Iterable, Optional

Coord = Tuple[int, int]

@dataclass(frozen=True)
class Grid:
    rows: List[str]
    wall: str = "#"

    def shape(self) -> Tuple[int, int]:
        R = len(self.rows)
        C = max((len(r) for r in self.rows), default=0)
        return R, C

    def normalized(self) -> "Grid":
        """Pad les lignes courtes avec murs pour obtenir un rectangle cohérent."""
        R, C = self.shape()
        padded = [r + self.wall * (C - len(r)) for r in self.rows]
        return Grid(padded, self.wall)

    def in_bounds(self, p: Coord) -> bool:
        r, c = p
        R, C = self.shape()
        return 0 <= r < R and 0 <= c < C

    def passable(self, p: Coord) -> bool:
        r, c = p
        return self.rows[r][c] != self.wall

    def neighbors4(self, p: Coord) -> Iterable[Coord]:
        r, c = p
        for dr, dc in ((-1,0),(1,0),(0,-1),(0,1)):  # N,S,W,E (déterministe)
            q = (r+dr, c+dc)
            if self.in_bounds(q) and self.passable(q):
                yield q

def find_char(g: Grid, ch: str) -> Optional[Coord]:
    for r, row in enumerate(g.rows):
        c = row.find(ch)
        if c != -1:
            return (r, c)
    return None

def parse_unweighted(text: str) -> Tuple[Grid, Coord, Coord]:
    rows = [line.rstrip("\n") for line in text.splitlines() if line.strip("\n")]
    g = Grid(rows).normalized()
    s = find_char(g, 'S')
    e = find_char(g, 'E')
    if s is None or e is None:
        raise ValueError("Start 'S' ou End 'E' manquant")
    if not g.passable(s) or not g.passable(e):
        raise ValueError("S/E sur un mur")
    return g, s, e

def parse_weighted(text: str):
    """Retourne (grid, start, end, weights) où weights[r][c] est le coût >=1 ou None si mur."""
    rows = [line.rstrip("\n") for line in text.splitlines() if line.strip("\n")]
    g = Grid(rows).normalized()
    s = find_char(g, 'S')
    e = find_char(g, 'E')
    if s is None or e is None:
        raise ValueError("Start 'S' ou End 'E' manquant")
    R, C = g.shape()
    weights = [[None]*C for _ in range(R)]
    for r in range(R):
        for c in range(C):
            ch = g.rows[r][c]
            if ch == g.wall:
                weights[r][c] = None
            elif ch in ('S','E','.'):
                weights[r][c] = 1
            elif ch.isdigit():
                weights[r][c] = int(ch)
                if weights[r][c] < 0:
                    raise ValueError("Poids négatif non supporté")
            else:
                raise ValueError(f"Caractère inconnu: {ch!r}")
    return g, s, e, weights