# 🔷 Bell State Algorithm (Quantum Entanglement)

## 📌 Overview
This project demonstrates **quantum entanglement** using the Bell State algorithm implemented in Qiskit.

The Bell state is one of the most fundamental concepts in quantum computing, showing how two qubits can become correlated.

---

## ⚙️ How It Works

1. Start with two qubits in state:
   |00⟩

2. Apply Hadamard (H) gate:
   - Creates superposition

3. Apply CNOT gate:
   - Creates entanglement

4. Measure both qubits

---

## 🧠 Output

After running the circuit multiple times, results are:

- ✅ 00  
- ✅ 11  
- ❌ 01  
- ❌ 10  

This proves **entanglement**

---

## 💻 Code

```python
from qiskit import QuantumCircuit
from qiskit_aer import Aer

qc = QuantumCircuit(2, 2)

qc.h(0)
qc.cx(0, 1)

qc.measure([0, 1], [0, 1])

simulator = Aer.get_backend('qasm_simulator')
job = simulator.run(qc, shots=1000)
result = job.result()

counts = result.get_counts()
print(counts)