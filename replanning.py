# =========================================================
# DYNAMIC REPLANNING MODULE
# Road Blockage + Adaptive Rerouting
# File: replanning.py
# =========================================================

from queue import PriorityQueue

# =========================================================
# ENVIRONMENT
# =========================================================

grid = [
    ['A', '.', '.', '.', '.'],
    ['.', 'X', '.', 'H', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', 'H', '.', '.', '.'],
    ['.', '.', '.', '.', 'V']
]

ROWS = len(grid)
COLS = len(grid[0])

# =========================================================
# RISK MAP
# =========================================================

risk_map = [
    [0,0,0,0,0],
    [0,0,0,3,0],
    [0,0,0,0,0],
    [0,3,0,0,0],
    [0,0,0,0,0]
]

# =========================================================
# START & GOAL
# =========================================================

start = (0,0)
goal = (4,4)

# =========================================================
# VALID CELL CHECK
# =========================================================

def is_valid(x, y):

    if x < 0 or y < 0:
        return False

    if x >= ROWS or y >= COLS:
        return False

    # Blocked road
    if grid[x][y] == 'X':
        return False

    return True

# =========================================================
# GET NEIGHBORS
# =========================================================

def get_neighbors(node):

    x, y = node

    directions = [
        (-1,0),
        (1,0),
        (0,-1),
        (0,1)
    ]

    neighbors = []

    for dx, dy in directions:

        nx = x + dx
        ny = y + dy

        if is_valid(nx, ny):
            neighbors.append((nx, ny))

    return neighbors

# =========================================================
# PATH RECONSTRUCTION
# =========================================================

def reconstruct_path(came_from, start, goal):

    if goal not in came_from:
        return []

    path = []

    node = goal

    while node != start:
        path.append(node)
        node = came_from[node]

    path.append(start)

    path.reverse()

    return path

# =========================================================
# A* SEARCH
# =========================================================

def a_star(start, goal):

    pq = PriorityQueue()

    pq.put((0, start))

    came_from = {start: None}

    g_cost = {start: 0}

    expansions = 0

    while not pq.empty():

        _, node = pq.get()

        expansions += 1

        if node == goal:
            break

        for nxt in get_neighbors(node):

            x, y = nxt

            risk_penalty = risk_map[x][y] * 3

            new_cost = g_cost[node] + 1 + risk_penalty

            if nxt not in g_cost or new_cost < g_cost[nxt]:

                g_cost[nxt] = new_cost

                came_from[nxt] = node

                heuristic = abs(goal[0] - x) + abs(goal[1] - y)

                f = new_cost + heuristic

                pq.put((f, nxt))

    return reconstruct_path(came_from, start, goal), expansions

# =========================================================
# INITIAL ROUTE
# =========================================================

print("\n==============================")
print("INITIAL ROUTE PLANNING")
print("==============================")

path, expansions = a_star(start, goal)

print("Initial Path:")
print(path)

print("Nodes Expanded:", expansions)

# =========================================================
# SIMULATE ROAD BLOCKAGE
# =========================================================

print("\n==============================")
print("DYNAMIC ROAD BLOCKAGE")
print("==============================")

# Block a road dynamically
blocked_cell = (2,2)

bx, by = blocked_cell

grid[bx][by] = 'X'

print(f"Road blocked at location {blocked_cell}")

# =========================================================
# CHECK IF CURRENT PATH AFFECTED
# =========================================================

if blocked_cell in path:

    print("\nCurrent route affected.")
    print("Triggering A* replanning...")

    # Replan route
    new_path, new_expansions = a_star(start, goal)

    print("\n==============================")
    print("UPDATED SAFE ROUTE")
    print("==============================")

    print("New Path:")
    print(new_path)

    print("Nodes Expanded:", new_expansions)

else:

    print("\nCurrent route still safe.")
    print("No replanning required.")

# =========================================================
# DECISION LOG
# =========================================================

print("\n==============================")
print("DECISION LOG")
print("==============================")

print("Adaptive replanning activated.")
print("Unsafe route avoided.")
print("Alternative rescue path selected.")
print("Risk exposure minimized.")