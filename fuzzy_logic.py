# =========================================================
# FUZZY LOGIC MODULE
# Disaster Risk & Rescue Priority Decision
# File: fuzzy_logic.py
# =========================================================

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# =========================================================
# INPUT VARIABLES
# =========================================================

# Risk level (0 - 10)
risk = ctrl.Antecedent(np.arange(0, 11, 1), 'risk')

# Victim severity (0 - 10)
severity = ctrl.Antecedent(np.arange(0, 11, 1), 'severity')

# =========================================================
# OUTPUT VARIABLE
# =========================================================

# Rescue priority (0 - 10)
priority = ctrl.Consequent(np.arange(0, 11, 1), 'priority')

# =========================================================
# MEMBERSHIP FUNCTIONS
# =========================================================

# Risk membership
risk['low'] = fuzz.trimf(risk.universe, [0, 0, 5])
risk['medium'] = fuzz.trimf(risk.universe, [2, 5, 8])
risk['high'] = fuzz.trimf(risk.universe, [5, 10, 10])

# Severity membership
severity['low'] = fuzz.trimf(severity.universe, [0, 0, 5])
severity['medium'] = fuzz.trimf(severity.universe, [2, 5, 8])
severity['high'] = fuzz.trimf(severity.universe, [5, 10, 10])

# Priority membership
priority['low'] = fuzz.trimf(priority.universe, [0, 0, 5])
priority['medium'] = fuzz.trimf(priority.universe, [2, 5, 8])
priority['high'] = fuzz.trimf(priority.universe, [5, 10, 10])

# =========================================================
# FUZZY RULES
# =========================================================

rule1 = ctrl.Rule(
    risk['high'] & severity['high'],
    priority['high']
)

rule2 = ctrl.Rule(
    risk['medium'] & severity['high'],
    priority['high']
)

rule3 = ctrl.Rule(
    risk['low'] & severity['high'],
    priority['medium']
)

rule4 = ctrl.Rule(
    risk['high'] & severity['medium'],
    priority['high']
)

rule5 = ctrl.Rule(
    risk['medium'] & severity['medium'],
    priority['medium']
)

rule6 = ctrl.Rule(
    risk['low'] & severity['low'],
    priority['low']
)

# =========================================================
# CONTROL SYSTEM
# =========================================================

priority_ctrl = ctrl.ControlSystem([
    rule1,
    rule2,
    rule3,
    rule4,
    rule5,
    rule6
])

priority_simulation = ctrl.ControlSystemSimulation(priority_ctrl)

# =========================================================
# SAMPLE INPUT
# =========================================================

# Example:
# Risk = 8
# Severity = 9

priority_simulation.input['risk'] = 8
priority_simulation.input['severity'] = 9

# =========================================================
# COMPUTE FUZZY OUTPUT
# =========================================================

priority_simulation.compute()

# =========================================================
# RESULTS
# =========================================================

# =========================================================
# RESULTS
# =========================================================

print("\n==============================")
print("FUZZY LOGIC DECISION")
print("==============================")

print("Risk Level:", 8)

print("Victim Severity:", 9)

print("Calculated Rescue Priority:",
      round(priority_simulation.output['priority'], 2))

# =========================================================
# INTERPRETATION
# =========================================================

score = priority_simulation.output['priority']

if score >= 7:
    print("Decision: VERY HIGH PRIORITY RESCUE")

elif score >= 4:
    print("Decision: MEDIUM PRIORITY RESCUE")

else:
    print("Decision: LOW PRIORITY RESCUE")

# =========================================================
# INTERPRETATION
# =========================================================

score = priority_simulation.output['priority']

if score >= 7:
    print("Decision: VERY HIGH PRIORITY RESCUE")

elif score >= 4:
    print("Decision: MEDIUM PRIORITY RESCUE")

else:
    print("Decision: LOW PRIORITY RESCUE")

# =========================================================
# VISUALIZATION
# =========================================================

risk.view()
severity.view()
priority.view()

priority.view(sim=priority_simulation)