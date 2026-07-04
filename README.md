# Implementation of Informed Search Algorithm

A Python implementation of the **8-Puzzle Problem** solved using two informed
(heuristic-driven) search strategies:

1. **Greedy Best First Search (GBFS)** — `gbfs.py`
2. **A\* Search** — `astar.py`

---

## About the Problem

The 8-puzzle is a 3×3 sliding-tile board with eight numbered tiles and one
empty cell (`0`). Any tile next to the empty cell can slide into it. Starting
from a scrambled arrangement, the goal is to reach a target arrangement using
as few slides as possible.

**Initial State**

```
2 3 5
4 _ 8
1 6 7
```

**Goal State**

```
1 2 3
4 5 6
7 8 _
```

Each state is stored as a flat 9-value tuple read left-to-right, top-to-bottom
(the initial state above is `(2, 3, 5, 4, 0, 8, 1, 6, 7)`), with `0` marking
the empty cell. Every slide costs 1, so the path cost of a solution is just
the number of slides taken.

## Heuristics

| Algorithm | Heuristic | Idea |
|---|---|---|
| GBFS | Misplaced Tiles | Counts how many tiles are not in their goal cell (blank excluded). Cheap but crude. |
| A\* | Manhattan Distance | Sums each tile's row + column distance from its goal cell. Admissible — never overestimates the true cost. |

## Files

| File | Description |
|---|---|
| `gbfs.py` | Greedy Best First Search — orders the frontier by `h(n)` alone. |
| `astar.py` | A\* Search — orders the frontier by `f(n) = g(n) + h(n)`. |

## Running the Scripts

Requires Python 3.7+, no external dependencies.

```bash
python3 gbfs.py
python3 astar.py
```

Each script prints the Initial State, the Goal State, the full step-by-step
solution path, the number of states expanded, and the final path cost.

## Results

| Metric | GBFS (Misplaced Tiles) | A\* (Manhattan Distance) |
|---|---|---|
| Path Cost (moves) | 50 | **16 (optimal)** |
| States Expanded | 256 | 130 |
| Optimality Guarantee | No | Yes (admissible heuristic) |

GBFS reaches the goal but takes a much longer, suboptimal route since it
never weighs the cost already spent against the heuristic estimate. A* finds
the provably shortest solution because Manhattan Distance is admissible and
its scoring accounts for both `g(n)` and `h(n)`.

## Author

Sandra Maria Shaji — 2562106