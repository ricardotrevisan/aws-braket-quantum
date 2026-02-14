# deutsch_braket.py
from braket.circuits import Circuit
from braket.devices import LocalSimulator

# Oracle balanceado: f(x) = x (implementado com CNOT)
def oracle_balanceado():
    return Circuit().cnot(0, 1)

# Oracle constante: f(x) = 0 (não faz nada)
def oracle_constante():
    return Circuit()

def deutsch(oracle: Circuit, shots: int = 100):
    circuit = Circuit()

    # Qubit 1 em |1>
    circuit.x(1)

    # Hadamard nos dois qubits
    circuit.h(0).h(1)

    # Aplica oracle
    circuit.add_circuit(oracle)

    # Hadamard no qubit de entrada
    circuit.h(0)

    # Mede apenas o qubit 0
    circuit.probability(target=[0])

    device = LocalSimulator()
    result = device.run(circuit, shots=shots).result()
    p0, p1 = result.values[0]  # Probabilidades de medir 0 ou 1 no qubit 0

    if p0 > p1:
        return "Função constante"

    print("Probabilidades:", result.values[0])

    return "Função balanceada"

if __name__ == "__main__":
    print("Teste com oracle constante:", deutsch(oracle_constante()))
    print("Teste com oracle balanceado:", deutsch(oracle_balanceado()))
