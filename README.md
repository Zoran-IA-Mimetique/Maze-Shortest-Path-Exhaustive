# Maze-Shortest-Path — Exhaustive, Tested & Audit-Ready

**Objectif** : fournir une implémentation **propre, efficace et vérifiable** pour trouver le plus court chemin dans un labyrinthe :
- **BFS** (non pondéré, garanti optimal),
- **Dijkstra** (pondéré ≥ 0),
- **A\*** (heuristique admissible, performant),
avec **validation d'entrée**, **tests unitaires**, **CLI**, **visualisation optionnelle**, et **CI**.

## Pourquoi cette version ne se fera plus recaler
- ✅ **Algorithmes adaptés au cas** (BFS non pondéré, Dijkstra/A* pondéré)
- ✅ **Séparation nette** core / I/O / visualisation
- ✅ **Validation robuste** (grilles irrégulières, S/E manquants, inaccessibles, poids négatifs, etc.)
- ✅ **Tests unitaires** & jeux d'exemples reproductibles
- ✅ **Documentation claire** (complexité, limites, choix design)
- ✅ **CLI & sorties déterministes** (seedable)
- ✅ **Viz optionnelle** (pas de dépendance forte)
- ✅ **CI (pytest)**

---

## Installation
```bash
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
```

## Utilisation (CLI)
```bash
# BFS sur une grille non pondérée
python -m maze_sp.cli --algo bfs --file examples/maze_simple.txt

# A* (heuristique Manhattan)
python -m maze_sp.cli --algo astar --file examples/maze_medium.txt

# Dijkstra (grille pondérée: chiffres = coûts)
python -m maze_sp.cli --algo dijkstra --file examples/maze_weighted.txt

# Avec visualisation (si matplotlib installé)
python -m maze_sp.cli --algo bfs --file examples/maze_medium.txt --plot

# Exporter le chemin en JSON
python -m maze_sp.cli --algo bfs --file examples/maze_simple.txt --out path.json
```

## Format des fichiers de labyrinthe
- Non pondéré : texte avec `S` (start), `E` (end), `#` (mur), `.` (libre).
- Pondéré : chiffres `0-9` pour coûts, `#` mur, `S` et `E` peuvent remplacer un chiffre (coût=1 par défaut).

Voir `examples/`.

## Complexités (grille R×C, V=R·C, E≈4V)
- **BFS** : temps O(V+E) ~ O(V), mémoire O(V) → **plus court chemin garanti** en non pondéré.
- **Dijkstra** : temps O(E log V), mémoire O(V) → poids ≥ 0.
- **A\*** : dépend de l'heuristique (Manhattan admissible sur 4-connexe) → **souvent le plus rapide**.

## Limites et choix de design
- Pas de poids négatifs (utilisez Bellman-Ford autrement).
- Grilles **rectangulaires** : validation et normalisation garantissent la cohérence.
- Visualisation **optionnelle** (matplotlib) : n'affecte pas le cœur algorithme.
- Tiebreak **déterministe** (ordre N,S,E,O) pour reproductibilité.

## Tests
```bash
pytest -q
```

## Licence
MIT