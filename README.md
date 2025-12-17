# Study Note: Establishing QUBO and QAOA in Qiskit

![QuantumComputing](https://img.shields.io/badge/Qiskit-IBM_Quantum_Computing-red)
![Python](https://img.shields.io/badge/Python-Open_source_SDK-yellow)
![StudyNote](https://img.shields.io/badge/Note-Learning_Log-green)

## 📖 Overview

Problem: Is there any priciple or step to establish QUBO and QAOA with Qiskit? To establish QUBO and QAOA in Qiskit, we may follow the **"Optimization Stack"** design pattern. [Qiskit](https://quantum.cloud.ibm.com/docs/en/guides) abstracts the complex mathematical conversions (Problem $\to$ QUBO $\to$ Ising) into specific classes so you don't have to calculate penalty terms manually.Here is the standard workflow principle and the implementation steps using the modern Qiskit 1.x stack (`qiskit-optimization` and `qiskit-algorithms`).

## 🚀 Key Principles: The Optimization Stack

In Qiskit, there is no need to write Pauli strings manually for the constraints. We could build a "High-Level Model" and let the SDK handle the reduction.

1. **QuadraticProgram (The Model):** I define my variables, objective, and constraints (even inequality constraints) algebraically.

2. **Converters (The Translator):** Qiskit automatically converts this model into a QUBO by checking for constraints and adding penalty terms (Slack variables + Lagrange multipliers).

3. **MinimumEigenOptimizer (The Bridge):** This class accepts the QuadraticProgram, converts it to an Ising Hamiltonian (Pauli operators), feeds it to QAOA, and then decodes the result back into your original 

## 👟 The Steps (Implementation)

All the libraries we need and could be `pip install` in the python virtual environment: `qiskit`, `qiskit-optimization`, `qiskit-algorithms`.

1. **Step 1 - Define the Problem (QuadraticProgram):** Instead of manually calculating matrices, use the QuadraticProgram class to define the math.

2. **Step 2 - Convert to QUBO (Implicit or Explicit):** If I have constraints, the problem is not yet a QUBO. I could convert it manually to inspect the penalties, or let the solver do it automatically.

3. **Step 3 - Configure QAOA (Sampler & Optimizer):** Now I set up the quantum algorithm. Note that in modern Qiskit, we use `qiskit_algorithms` (which effectively replaces the deprecated `qiskit.algorithms`).

```python
# Example...
from qiskit_algorithms.optimizers import COBYLA

# Sampler has been deprecated and replaced with StatevectorSampler
from qiskit.primitives import StatevectorSampler
```

4. **Step 4 - Solve with `MinimumEigenOptimizer`:** This is the "SDK Design" piece that wraps everything together. It takes our high-level `problem`, handles the Ising mapping, runs QAOA, and maps the result back.

## 👨‍💻 Author

**Jacob Lin**
_Algorithm Engineer & Full-Stack Developer_
[LinkedIn](https://www.linkedin.com/in/dachunglin) | [Email](mailto:overcomerlin@gmail.com)

_"A ranger soaring through the world of algorithms."_