# optimizer.py - The Classical Guide (Fraud Detection)

import numpy as np
from scipy.optimize import minimize
from circuit import build_qaoa_circuit
from backend import get_backend

# Fake Bank Data: Transactions between 4 accounts (0, 1, 2, 3)
# Let's say Accounts 0 & 1 are a fraud ring, and 2 & 3 are normal.
GRAPH_EDGES = [
    (0, 1), # Heavy transaction between Fraudsters
    (2, 3), # Normal transaction between legit users
    (0, 2), # Suspicious cross-group transaction
    (1, 3)  # Suspicious cross-group transaction
]

ACCOUNT_NAMES = {0: "Account A", 1: "Account B", 2: "Account C", 3: "Account D"}

def get_expected_cost(params):
    """
    The Scissors: Runs the circuit and calculates how many web connections we 'cut'.
    """
    gamma, beta = params
    circuit = build_qaoa_circuit(GRAPH_EDGES, gamma, beta)
    backend = get_backend()
    job = backend.run(circuit, shots=1024)
    counts = job.result().get_counts()

    total_shots = sum(counts.values())
    expected_cut = 0.0

    for state, count in counts.items():
        state_4bit = state[-4:] # Get the last 4 bits
        probability = count / total_shots

        # Calculate Max-Cut for this state
        cut = 0
        for edge in GRAPH_EDGES:
            # If the two accounts in the edge are in different groups (0 and 1), it's a 'cut'
            # Note: Qiskit reads bits in reverse, so we reverse the string to match qubit index
            if state_4bit[::-1][edge[0]] != state_4bit[::-1][edge[1]]:
                cut += 1
                
        expected_cut += probability * cut

    # We want to MAXIMIZE the cut, so we minimize the negative cut for the optimizer
    return -expected_cut

def optimize_fraud_detection():
    """
    The Game Loop: Finds the perfect Gamma and Beta to cut the web perfectly.
    """
    print("🔄 Starting QAOA Fraud Detection (Cutting the web...)")
    
    initial_params = np.random.uniform(0, 2 * np.pi, 2)

    result = minimize(
        fun=get_expected_cost, 
        x0=initial_params, 
        method='COBYLA', 
        options={'maxiter': 20} 
    )

    best_gamma, best_beta = result.x
    max_cut = -result.fun

    print(f"✅ Maximum edges cut: {max_cut:.2f}")
    print(f"🎛️ Best Knobs -> Gamma: {best_gamma:.2f}, Beta: {best_beta:.2f}")

    # Run final circuit with the perfect cut
    final_circuit = build_qaoa_circuit(GRAPH_EDGES, best_gamma, best_beta)
    backend = get_backend()
    final_counts = backend.run(final_circuit, shots=4096).result().get_counts()

    best_state = max(final_counts, key=final_counts.get)
    state_4bit = best_state[-4:]

    # Interpret the groups based on the winning bitstring
    group_0 = []
    group_1 = []
    for i in range(4):
        if state_4bit[::-1][i] == '0':
            group_0.append(ACCOUNT_NAMES[i])
        else:
            group_1.append(ACCOUNT_NAMES[i])

    return {
        "group_0_accounts": group_0,
        "group_1_accounts": group_1,
        "quantum_state": state_4bit,
        "probability_of_separation": f"{(final_counts[best_state] / 4096) * 100:.1f}%",
        "algorithm": "QAOA Graph Partitioning (Max-Cut)"
    }