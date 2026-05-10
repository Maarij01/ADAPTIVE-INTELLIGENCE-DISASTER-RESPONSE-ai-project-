# =========================================================
# VISUALIZATION MODULE
# Grid + Hazards + Rescue Path Visualization
# File: visualization.py
# =========================================================

import matplotlib.pyplot as plt
import numpy as np

# =========================================================
# GRID ENVIRONMENT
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
# SAMPLE PATH
# =========================================================

path = [
    (0,0),
    (0,1),
    (0,2),
    (1,2),
    (2,2),
    (3,2),
    (4,2),
    (4,3),
    (4,4)
]

# =========================================================
# CREATE NUMERIC MAP
# =========================================================

# 0 = normal
# 1 = hazard
# 2 = blocked road
# 3 = victim
# 4 = ambulance/base
# 5 = path

visual_grid = np.zeros((ROWS, COLS))

for i in range(ROWS):

    for j in range(COLS):

        cell = grid[i][j]

        if cell == 'H':
            visual_grid[i][j] = 1

        elif cell == 'X':
            visual_grid[i][j] = 2

        elif cell == 'V':
            visual_grid[i][j] = 3

        elif cell == 'A':
            visual_grid[i][j] = 4

# =========================================================
# DRAW PATH
# =========================================================

for x, y in path:

    # Avoid overwriting base/victim
    if visual_grid[x][y] == 0:
        visual_grid[x][y] = 5

# =========================================================
# PLOT GRID
# =========================================================

fig, ax = plt.subplots(figsize=(7,7))

ax.imshow(visual_grid)

# =========================================================
# ADD LABELS
# =========================================================

for i in range(ROWS):

    for j in range(COLS):

        text = ""

        if grid[i][j] == 'A':
            text = "A"

        elif grid[i][j] == 'V':
            text = "V"

        elif grid[i][j] == 'H':
            text = "H"

        elif grid[i][j] == 'X':
            text = "X"

        elif (i,j) in path:
            text = "*"

        ax.text(
            j,
            i,
            text,
            ha='center',
            va='center',
            fontsize=14,
            fontweight='bold'
        )

# =========================================================
# GRID SETTINGS
# =========================================================

ax.set_xticks(np.arange(-0.5, COLS, 1))
ax.set_yticks(np.arange(-0.5, ROWS, 1))

ax.grid(color='black', linewidth=2)

ax.set_xticklabels([])
ax.set_yticklabels([])

# =========================================================
# TITLE
# =========================================================

plt.title("AIDRA Disaster Rescue Visualization")

# =========================================================
# SHOW VISUALIZATION
# =========================================================

plt.show()