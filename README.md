   # 🕵️‍♂️ Quantum Fraud Detection System

   A hybrid quantum-classical web application that uses QAOA Graph Partitioning (Max-Cut) to detect fraud rings in bank transaction networks.

   ## 🏗️ Architecture
   This project uses a modular, enterprise-grade architecture:
   - **`config.py`**: The control panel (settings and shots).
   - **`circuit.py`**: The quantum blueprint (builds the QAOA circuit with entanglement for graph edges).
   - **`backend.py`**: The hardware abstraction (connects to the AerSimulator).
   - **`optimizer.py`**: The classical brain (calculates the Max-Cut to separate fraud rings).
   - **`app.py`**: The web API (FastAPI endpoint to serve the results).

   ## 🚀 How to Run

   ### 1. Install Dependencies
   ```bash
   pip install qiskit qiskit-aer fastapi uvicorn scipy