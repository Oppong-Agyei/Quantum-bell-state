import numpy as np

"""
Quantum Gates

"""

H = (1/ np.sqrt(2)) * np.array([
    [1,  1],
    [1, -1]
])

I = np.eye(2)

CNOT = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 1, 0]
])

"""
Initial State |00⟩
"""


# |00⟩ in computational basis

state = np.array([1, 0, 0, 0], dtype=complex)

print("Initial state |00⟩:\n", state)


# Applying Hadamard to qubit 0

H_on_qubit_0 = np.kron(H, I)

print("\nAfter Hadamrd on qubit 0:\n", state)



"""
Applying CNOT
"""

state = CNOT @ state

print("\nBell state:\n", state)

# Measurement Simulation

def measure(state, shots=1000):
    probabilities = np.abs(state) ** 2
    outcomes = ["00", "01", "10", "11"]
    results = np.random.choice(outcomes, size=shots, p=probabilities)

    counts = {outcome: 0 for outcome in outcomes}
    for r in results:
        counts[r] += 1
    return counts

# Run measurements
results = measure(state, shots=1000)

print("\nMeasurement results (1000 shots):")
for outcome, count in results.items():
    print(f"{outcome}: {count}")