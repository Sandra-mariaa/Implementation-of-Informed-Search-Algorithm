"""
astar.py
--------
Solves the same instance of the 8-Puzzle using A* Search.

Instead of ranking states by the heuristic alone, A* scores each one
with f(n) = g(n) + h(n): g(n) is the cost already spent reaching that
state, and h(n) is the Manhattan Distance estimate of what's left.
Because Manhattan Distance never overestimates the true remaining
cost, this scoring rule guarantees the path A* returns is optimal.
"""

import heapq

GOAL_STATE = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)

INITIAL_STATE = (2, 3, 5,
                  4, 0, 8,
                  1, 6, 7)


def manhattan_distance(state, goal=GOAL_STATE):
    """h(n): total row+column distance of every tile from its goal cell."""
    total = 0
    for index, tile in enumerate(state):
        if tile == 0:
            continue
        goal_index = goal.index(tile)
        r1, c1 = divmod(index, 3)
        r2, c2 = divmod(goal_index, 3)
        total += abs(r1 - r2) + abs(c1 - c2)
    return total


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


def a_star_search(start, goal):
    """
    Expands states in order of f(n) = g(n) + h(n).

    Returns (path, cost, nodes_expanded), where path is the list of
    states from start to goal (inclusive) and cost is its length in
    moves, or (None, None, nodes_expanded) if no path exists.
    """
    tie_breaker = 0  # keeps heapq happy when two states share the same f(n)
    best_cost = {start: 0}
    frontier = [(manhattan_distance(start, goal), tie_breaker, start, [start])]
    heapq.heapify(frontier)
    seen = set()
    nodes_expanded = 0

    while frontier:
        f_value, _, node, path_so_far = heapq.heappop(frontier)

        if node in seen:
            continue
        seen.add(node)
        nodes_expanded += 1

        if node == goal:
            return path_so_far, best_cost[node], nodes_expanded

        for _, child in get_neighbors(node):
            tentative_cost = best_cost[node] + 1
            if child not in best_cost or tentative_cost < best_cost[child]:
                best_cost[child] = tentative_cost
                f_score = tentative_cost + manhattan_distance(child, goal)
                tie_breaker += 1
                heapq.heappush(frontier, (f_score, tie_breaker, child, path_so_far + [child]))

    return None, None, nodes_expanded


if __name__ == "__main__":
    print("=========================================")
    print(" 8-TILE PROBLEM : A* SEARCH")
    print("=========================================\n")

    print("Initial State:")
    print_state(INITIAL_STATE)
    print("Goal State:")
    print_state(GOAL_STATE)

    path, cost, expanded = a_star_search(INITIAL_STATE, GOAL_STATE)

    if path:
        print(f"Solution found in {cost} moves")
        print(f"Nodes expanded: {expanded}\n")
        print("Path from Initial State to Goal State:\n")
        for step, state in enumerate(path):
            print(f"Step {step}:")
            print_state(state)
        print(f"PATH COST g(n) (Total number of moves) = {cost}")
    else:
        print("No solution found.")
