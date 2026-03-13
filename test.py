from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

# 1. Create a quantum circuit
qc = QuantumCircuit(2)
qc.h(0)           # Apply a Hadamard gate to qubit 0 (puts it in superposition)
qc.cx(0, 1)       # Apply a CNOT gate with control 0 and target 1 (entangles them)
qc.measure_all()  # Measure all qubits

print("Quantum Circuit:")
print(qc.draw())

# 2. Run the circuit using the StatevectorSampler primitive (Qiskit 2.x)
# This simulates the circuit and gives us the probabilities of measuring each state
sampler = StatevectorSampler()
job = sampler.run([qc])
result = job.result()

print("\nMeasurement counts (should be roughly ~50% for 00 and ~50% for 11):")
print(result[0].data.meas.get_counts())
