# ============================
# MAIN FILE
# Run Environment + Search Algorithms
# ============================

from environment import Environment
from search_algorithms import bfs, dfs, greedy_best_first, a_star

# Create environment
env = Environment(size=15)

# Start = ambulance base
start = env.ambulance_pos

# Goal = first victim
goal = env.victims[0]

print("Start Position:", start)
print("Goal Position (victim):", goal)

# Run BFS
path_bfs, exp_bfs = bfs(env, start, goal)

# Run DFS
path_dfs, exp_dfs = dfs(env, start, goal)

# Run Greedy
path_greedy, exp_greedy = greedy_best_first(env, start, goal)

# Run A*
path_astar, exp_astar = a_star(env, start, goal)

print("\n===== BFS =====")
print("Path:", path_bfs)
print("Nodes Expanded:", exp_bfs)

print("\n===== DFS =====")
print("Path:", path_dfs)
print("Nodes Expanded:", exp_dfs)

print("\n===== GREEDY BEST-FIRST =====")
print("Path:", path_greedy)
print("Nodes Expanded:", exp_greedy)

print("\n===== A* SEARCH =====")
print("Path:", path_astar)
print("Nodes Expanded:", exp_astar)






from environment import Environment, AMB
from search_algorithms import bfs, dfs, greedy_best_first, a_star
from csp_solver import CSPSolver # ← matches your filename

if __name__ == "__main__":
    env = Environment(size=15)

    #... your existing BFS/DFS/A* code...

    # ===== CSP RESOURCE ALLOCATION =====
    print("\n===== CSP RESOURCE ALLOCATION =====")

    # Define 2 ambulances for demo
    ambulances = [
        {"id": 1, "pos": (0, 0), "fuel": 50, "capacity": 3},
        {"id": 2, "pos": (0, 14), "fuel": 45, "capacity": 2},
    ]

    # Add second ambulance to grid so you can see it
    env.grid[0][14] = AMB

    solver = CSPSolver(env, ambulances, env.victims, env.medical_centers)
    allocation = solver.solve()

    if allocation:
        for amb_id, victim_list in allocation.items():
            amb_data = ambulances[amb_id-1]
            print(f"Ambulance {amb_id} at {amb_data['pos']}:")
            for v in victim_list:
                print(f" → Rescue victim at {v}")
    else:
        print("No feasible allocation. Try: more fuel, more ambulances, or fewer victims.")