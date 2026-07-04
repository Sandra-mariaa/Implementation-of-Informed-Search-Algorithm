"""
gbfs.py
-------
Solves a single instance of the 8-Puzzle using Greedy Best First Search.

The search orders its frontier purely by the heuristic estimate h(n) —
the count of misplaced tiles — with no regard for how much it already
cost to reach a state. This keeps each decision cheap to make, but it
comes at the price of any guarantee that the resulting path is short.
"""

import heapq

GOAL_STATE = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)

INITIAL_STATE = (2, 3, 5,
                  4, 0, 8,
                  1, 6, 7)


def misplaced_tiles(state, goal=GOAL_STATE):
    """h(n): how many tiles differ from their goal cell (the blank doesn't count)."""
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])


def get_neighbors(state):
    """Return every state reachable in one legal slide of the blank cell (0)."""
    neighbors = []
    blank = state.index(0)
    row, col = divmod(blank, 3)
    candidate_moves = {
        'UP': (row - 1, col),
        'DOWN': (row + 1, col),
        'LEFT': (row, col - 1),
        'RIGHT': (row, col + 1),
    }
    for direction, (r, c) in candidate_moves.items():
        if 0 <= r < 3 and 0 <= c < 3:
            target = r * 3 + c
            shifted = list(state)
            shifted[blank], shifted[target] = shifted[target], shifted[blank]
            neighbors.append((direction, tuple(shifted)))
    return neighbors


def print_state(state):
    """Pretty-print a state as a 3x3 grid, with the blank shown as an underscore."""
    for i in range(0, 9, 3):
        row = state[i:i + 3]
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print()


def greedy_best_first_search(start, goal):
    """
    Expands states greedily in order of h(n) alone.

    Returns (path, nodes_expanded), where path is the list of states
    from start to goal (inclusive), or (None, nodes_expanded) if no
    path exists.
    """
    tie_breaker = 0  # keeps heapq happy when two states share the same h(n)
    frontier = [(misplaced_tiles(start, goal), tie_breaker, start, [start])]
    heapq.heapify(frontier)
    seen = set()
    nodes_expanded = 0

    while frontier:
        h_value, _, node, path_so_far = heapq.heappop(frontier)

        if node in seen:
            continue
        seen.add(node)
        nodes_expanded += 1

        if node == goal:
            return path_so_far, nodes_expanded

        for _, child in get_neighbors(node):
            if child not in seen:
                tie_breaker += 1
                heapq.heappush(
                    frontier,
                    (misplaced_tiles(child, goal), tie_breaker, child, path_so_far + [child])
                )

    return None, nodes_expanded


if __name__ == "__main__":
    print("=========================================")
    print(" 8-TILE PROBLEM : GREEDY BEST FIRST SEARCH")
    print("=========================================\n")

    print("Initial State:")
    print_state(INITIAL_STATE)
    print("Goal State:")
    print_state(GOAL_STATE)

    path, expanded = greedy_best_first_search(INITIAL_STATE, GOAL_STATE)

    if path:
        move_count = len(path) - 1
        print(f"Solution found in {move_count} moves")
        print(f"Nodes expanded: {expanded}\n")
        print("Path from Initial State to Goal State:\n")
        for step, state in enumerate(path):
            print(f"Step {step}:")
            print_state(state)
        print(f"PATH COST (Total number of moves) = {move_count}")
    else:
        print("No solution found.")
