# circuit.py - The QAOA Circuit for Graph Partitioning (Fraud Detection)

from qiskit import QuantumCircuit
import numpy as np

def build_qaoa_circuit(graph_edges, gamma, beta):
    """
    graph_edges: A list of connections (transactions) between accounts.
                 Example: [(0, 1), (1, 2), (2, 3)] means Account 0 sent money to 1, etc.
    gamma: The Gravity knob (how much we separate the fraud ring from normal users)
    beta: The Bumper knob (how much we let the probabilities explore)
    """
    num_qubits = 4
    qc = QuantumCircuit(num_qubits)
    
    # 1. Superposition: Every account is in a blur of "Suspicious" or "Normal"
    qc.h(range(num_qubits))
    
    # 2. Cost Hamiltonian (The Transactions): 
    # For every pair of accounts that sent money to each other (an edge),
    # we entangle them and apply a rotation based on the 'gamma' knob.
    for edge in graph_edges:
        qc.cx(edge[0], edge[1])      # Entangle the two accounts
        qc.rz(gamma, edge[1])        # Rotate based on the connection cost
        qc.cx(edge[0], edge[1])      # Un-entangle (standard QAOA trick for graphs)
        
    # 3. Mixer (The Bumpers): Let the probabilities shift and explore
    for i in range(num_qubits):
        qc.rx(beta, i)
        
    # Measure to see which accounts are grouped together
    qc.measure_all()
    
    return qc