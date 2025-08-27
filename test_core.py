from maze_sp.utils.grid import parse_unweighted, parse_weighted
from maze_sp.algos.bfs import bfs_shortest_path
from maze_sp.algos.astar import astar
from maze_sp.algos.dijkstra import dijkstra

def test_unweighted_bfs_vs_astar():
    text = """
S..#
.#..
..#E
....
""".strip()
    g, s, e = parse_unweighted(text)
    pb = bfs_shortest_path(g, s, e)
    pa = astar(g, s, e)
    assert pb and pa
    assert len(pb) == len(pa)

def test_weighted_dijkstra():
    text = """
S12#34
1#2#3E
111#11
""".strip()
    g, s, e, w = parse_weighted(text)
    path = dijkstra(g, s, e, w)
    assert path and path[0] == s and path[-1] == e

def test_validation_errors():
    bad = "S#\n###\n###"
    try:
        parse_unweighted(bad)  # pas de E
        assert False, "aurait dû lever"
    except ValueError:
        assert True