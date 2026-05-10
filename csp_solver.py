# =========================================================
# CSP AMBULANCE ALLOCATION WITH MRV HEURISTIC
# File: csp_solver.py
# =========================================================

# -----------------------------
# Victims
# -----------------------------
victims = {
    "V1": {"priority": "High"},
    "V2": {"priority": "Medium"},
    "V3": {"priority": "High"},
    "V4": {"priority": "Low"}
}

# -----------------------------
# Ambulances
# -----------------------------
ambulances = {
    "A1": {
        "capacity": 2,
        "allowed": ["High", "Medium"]
    },

    "A2": {
        "capacity": 2,
        "allowed": ["Medium", "Low"]
    }
}

# =========================================================
# CHECK VALID ASSIGNMENT
# =========================================================
def is_valid(victim, ambulance, assignment):

    # Victim priority
    priority = victims[victim]["priority"]

    # Ambulance can handle this priority?
    if priority not in ambulances[ambulance]["allowed"]:
        return False

    # Capacity constraint
    assigned_count = list(assignment.values()).count(ambulance)

    if assigned_count >= ambulances[ambulance]["capacity"]:
        return False

    return True

# =========================================================
# GET DOMAIN VALUES
# =========================================================
def get_domain(victim, assignment):

    possible = []

    for ambulance in ambulances:

        if is_valid(victim, ambulance, assignment):
            possible.append(ambulance)

    return possible

# =========================================================
# MRV HEURISTIC
# Choose variable with minimum remaining values
# =========================================================
def select_unassigned_variable(assignment):

    unassigned = [v for v in victims if v not in assignment]

    # Minimum Remaining Values
    mrv_victim = None
    min_domain = float('inf')

    for victim in unassigned:

        domain_size = len(get_domain(victim, assignment))

        if domain_size < min_domain:
            min_domain = domain_size
            mrv_victim = victim

    return mrv_victim

# =========================================================
# BACKTRACKING CSP SOLVER
# =========================================================
def backtrack(assignment):

    # Goal test
    if len(assignment) == len(victims):
        return assignment

    # MRV victim selection
    victim = select_unassigned_variable(assignment)

    # Try possible ambulances
    for ambulance in get_domain(victim, assignment):

        # Assign
        assignment[victim] = ambulance

        # Recursive solve
        result = backtrack(assignment)

        if result is not None:
            return result

        # Backtrack
        del assignment[victim]

    return None

# =========================================================
# SOLVE CSP
# =========================================================
solution = backtrack({})

# =========================================================
# DISPLAY RESULTS
# =========================================================
print("\n===== CSP Ambulance Allocation =====")

if solution:

    for victim, ambulance in solution.items():

        priority = victims[victim]["priority"]

        print(f"{victim} ({priority}) --> {ambulance}")

else:
    print("No valid allocation found.")