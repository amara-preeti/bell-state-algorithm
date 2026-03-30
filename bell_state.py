from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create circuit
qc = QuantumCircuit(2, 2)

# Bell state
qc.h(0)
qc.cx(0, 1)

# Measure
qc.measure([0, 1], [0, 1])

# Simulator
simulator = Aer.get_backend('qasm_simulator')

# Run (NEW WAY)
job = simulator.run(qc, shots=1000)
result = job.result()

# Results
counts = result.get_counts()
print("Results:", counts)

# Plot
plot_histogram(counts)
plt.show()