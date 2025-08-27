from __future__ import annotations
import argparse, json, sys
from .utils.grid import parse_unweighted, parse_weighted, Grid
from .algos.bfs import bfs_shortest_path
from .algos.astar import astar
from .algos.dijkstra import dijkstra
from . import viz

def load_grid(path: str, weighted: bool):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    if weighted:
        return parse_weighted(text)
    else:
        g, s, e = parse_unweighted(text)
        return (g, s, e)

def main():
    ap = argparse.ArgumentParser(description="Maze shortest path (BFS/A*/Dijkstra)")
    ap.add_argument("--algo", choices=["bfs","astar","dijkstra"], required=True)
    ap.add_argument("--file", required=True, help="Path to maze file")
    ap.add_argument("--weighted", action="store_true", help="Interpret grid as weighted (digits)")
    ap.add_argument("--plot", action="store_true", help="Show matplotlib visualization")
    ap.add_argument("--out", default=None, help="Write path as JSON to file")
    args = ap.parse_args()

    if args.algo == "dijkstra" and not args.weighted:
        print("[WARN] Dijkstra utilisé sans poids → équivaut à BFS.", file=sys.stderr)

    try:
        if args.weighted:
            g, s, e, w = load_grid(args.file, True)
            path = dijkstra(g, s, e, w)
        else:
            tup = load_grid(args.file, False)
            g, s, e = tup
            if args.algo == "bfs":
                path = bfs_shortest_path(g, s, e)
            elif args.algo == "astar":
                path = astar(g, s, e)
            else:
                # Dijkstra sur poids=1
                import numpy as np
                R, C = g.shape()
                w = [[1]*C for _ in range(R)]
                path = dijkstra(g, s, e, w)
    except Exception as ex:
        print(f"[ERROR] {ex}", file=sys.stderr)
        sys.exit(2)

    if not path:
        print("[INFO] Aucun chemin trouvé.")
        sys.exit(1)

    print(f"Longueur du chemin: {len(path)}")
    if args.out:
        with open(args.out, 'w', encoding='utf-8') as f:
            json.dump(path, f)
        print(f"Chemin écrit dans {args.out}")

    if args.plot:
        try:
            viz.plot(g, path)
        except Exception as ex:
            print(f"[WARN] Viz indisponible: {ex}", file=sys.stderr)

if __name__ == "__main__":
    main()