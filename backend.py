# backend.py - The Hardware Abstraction

from qiskit_aer import AerSimulator
from config import BACKEND_NAME

def get_backend():
    if BACKEND_NAME == "aer_simulator":
        return AerSimulator()
    
    return AerSimulator() 