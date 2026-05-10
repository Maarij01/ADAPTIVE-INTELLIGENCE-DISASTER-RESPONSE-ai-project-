import numpy as np
import random
import matplotlib.pyplot as plt 

GRID_SIZE = 15

# Cell types
EMPTY   = 0
AMB     = 1
VICTIM  = 2
HAZARD  = 3
BLOCK   = 4
MEDICAL = 5

SYMBOLS = {
    EMPTY: "",
    AMB: "A",
    VICTIM: "V",
    HAZARD: "H",
    BLOCK: "X",
    MEDICAL: "M"
}
COLORS = [
    "#ffffff",  # EMPTY = white
    "#ffeb3b",  # AMB = yellow
    "#42a5f5",  # VICTIM = blue
    "#ef5350",  # HAZARD = red
    "#616161",  # BLOCK = gray
    "#66bb6a"   # MEDICAL = green
]
# Convert hex colors → RGB float
def hex_to_rgb_float(hex_color):
    h = hex_color.lstrip('#')
    return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))

RGB_COLORS = np.array([hex_to_rgb_float(c) for c in COLORS])



class Environment:
    def _init_(self, size=15):
        self.size = size
        self.grid = np.zeros((size, size), dtype=int)
        self.risk_map = np.random.rand(size, size)  # risk value 0–1
        self._place_ambulance()
        self._place_medical_centers()
        self._place_victims(5)
        self._place_hazards(20)
        self._place_blocked_roads(10)
    # -------------------------------------------------
    # Placement functions
    # -------------------------------------------------
    def _place_ambulance(self):
        self.grid[0][0] = AMB
        self.ambulance_pos = (0, 0)
    def _place_medical_centers(self):
        self.grid[self.size-2][self.size-2] = MEDICAL
        self.grid[self.size-2][1] = MEDICAL
    def _place_victims(self, count):
        self.victims = []
        for _ in range(count):
            while True:
                x = random.randint(0, self.size - 1)
                y = random.randint(0, self.size - 1)
                if self.grid[x][y] == EMPTY:
                    self.grid[x][y] = VICTIM
                    self.victims.append((x, y))
                    break
    def _place_hazards(self, count):
        for _ in range(count):
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            if self.grid[x][y] == EMPTY:
                self.grid[x][y] = HAZARD
    def _place_blocked_roads(self, count):
        for _ in range(count):
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            if self.grid[x][y] == EMPTY:
                self.grid[x][y] = BLOCK
    # -------------------------------------------------
    # Helper functions
    # -------------------------------------------------
    def is_valid(self, x, y):
        if 0 <= x < self.size and 0 <= y < self.size:
            return self.grid[x][y] != BLOCK
        return False
    def get_neighbors(self, pos):
        x, y = pos
        moves = [(1,0), (-1,0), (0,1), (0,-1)]
        result = []
        for dx, dy in moves:
            nx, ny = x+dx, y+dy
            if self.is_valid(nx, ny):
                result.append((nx, ny))
        return result
# Friendly colors for imshow
COLORS = [
    "#ffffff",  # EMPTY = white
    "#ffeb3b",  # AMB = yellow
    "#42a5f5",  # VICTIM = blue
    "#ef5350",  # HAZARD = red
    "#616161",  # BLOCK = gray
    "#66bb6a"   # MEDICAL = green
]

# Convert hex colors → RGB float (matplotlib requirement)
def hex_to_rgb_float(hex_color):
    h = hex_color.lstrip('#')
    return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))

RGB_COLORS = np.array([hex_to_rgb_float(c) for c in COLORS])


# ---------------------------------------------------------------------
# CREATE GRID
# ---------------------------------------------------------------------
def create_grid(size=GRID_SIZE):
    grid = np.zeros((size, size), dtype=int)

    # Ambulance base
    grid[0][0] = AMB

    # Medical centers
    grid[size-2][size-2] = MEDICAL
    grid[size-2][1] = MEDICAL

    # Victims
    for _ in range(5):
        while True:
            x, y = random.randint(0, size-1), random.randint(0, size-1)
            if grid[x][y] == EMPTY:
                grid[x][y] = VICTIM
                break

    # Hazards
    for _ in range(20):
        x, y = random.randint(0, size-1), random.randint(0, size-1)
        if grid[x][y] == EMPTY:
            grid[x][y] = HAZARD

    # Blocked roads
    for _ in range(10):
        x, y = random.randint(0, size-1), random.randint(0, size-1)
        if grid[x][y] == EMPTY:
            grid[x][y] = BLOCK

    return grid


# ---------------------------------------------------------------------
# PLOT GRID (NO ERRORS)
# ---------------------------------------------------------------------
def plot_grid(grid):
    size = grid.shape[0]

    color_map = np.zeros((size, size, 3))

    # Convert numeric grid into RGB
    for i in range(size):
        for j in range(size):
            color_map[i][j] = RGB_COLORS[grid[i][j]]

    plt.figure(figsize=(7,7))
    plt.imshow(color_map)

    # Add A, V, H, X, M text labels
    for i in range(size):
        for j in range(size):
            txt = SYMBOLS[grid[i][j]]
            if txt != "":
                plt.text(j, i, txt, ha='center', va='center',
                         fontsize=12, fontweight='bold', color='black')

    plt.xticks(range(size))
    plt.yticks(range(size))
    plt.grid(True, color="black", linewidth=0.3)
    plt.title("Disaster Simulation Grid with Labels")
    plt.show()


# ---------------------------------------------------------------------
# RUN
# ---------------------------------------------------------------------
if __name__ == "__main__":
    grid = create_grid()
    plot_grid(grid)
    
    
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
    while node != start:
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