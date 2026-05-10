# ============================
# SEARCH ALGORITHMS MODULE
# BFS, DFS, Greedy Best-First, A*
# ============================

from queue import PriorityQueue, deque

# Path reconstruction
def reconstruct_path(came_from, start, goal):
    if goal not in came_from:
        return []

    path = []
    node = goal
    while node!= start:
        path.append(node)
        node = came_from[node]
    path.append(start)
    path.reverse()
    return path

# ---------------------------------------------------
# BFS
# ---------------------------------------------------
def bfs(env, start, goal):
    queue = deque([start])
    visited = {start}
    came_from = {start: None}
    expansions = 0

    while queue:
        node = queue.popleft()
        expansions += 1
        if node == goal:
            break

        for nxt in env.get_neighbors(node):
            if nxt not in visited:
                visited.add(nxt)
                came_from[nxt] = node
                queue.append(nxt)

    return reconstruct_path(came_from, start, goal), expansions

# ---------------------------------------------------
# DFS
# ---------------------------------------------------
def dfs(env, start, goal):
    stack = [start]
    visited = {start}
    came_from = {start: None}
    expansions = 0

    while stack:
        node = stack.pop()
        expansions += 1
        if node == goal:
            break

        for nxt in env.get_neighbors(node):
            if nxt not in visited:
                visited.add(nxt)
                came_from[nxt] = node
                stack.append(nxt)

    return reconstruct_path(came_from, start, goal), expansions

# ---------------------------------------------------
# Greedy Best-First Search
# ---------------------------------------------------
def greedy_best_first(env, start, goal):
    pq = PriorityQueue()
    h = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])

    pq.put((0, start))
    visited = {start}
    came_from = {start: None}
    expansions = 0

    while not pq.empty():
        _, node = pq.get()
        expansions += 1

        if node == goal:
            break

        for nxt in env.get_neighbors(node):
            if nxt not in visited:
                visited.add(nxt)
                came_from[nxt] = node
                pq.put((h(nxt, goal), nxt))

    return reconstruct_path(came_from, start, goal), expansions

# ---------------------------------------------------
# A* Search (risk-aware)
# ---------------------------------------------------
def a_star(env, start, goal, risk_weight=4):
    pq = PriorityQueue()
    h = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])

    pq.put((0, start))
    came_from = {start: None}
    g_cost = {start: 0}
    expansions = 0

    while not pq.empty():
        _, node = pq.get()
        expansions += 1

        if node == goal:
            break

        for nxt in env.get_neighbors(node):
            rx, ry = nxt
            risk_penalty = env.risk_map[rx][ry] * risk_weight
            new_cost = g_cost[node] + 1 + risk_penalty

            if nxt not in g_cost or new_cost < g_cost[nxt]:
                g_cost[nxt] = new_cost
                came_from[nxt] = node
                f = new_cost + h(nxt, goal)
                pq.put((f, nxt))

    return reconstruct_path(came_from, start, goal), expansions