from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np

def generate_bb84_key(num_bits=256):
    """
    Simulates the BB84 Quantum Key Distribution protocol.
    Provides a secure sifted key without eavesdropper presence.
    """
    alice_bits = np.random.randint(2, size=num_bits)
    alice_bases = np.random.randint(2, size=num_bits)
    
    qc = QuantumCircuit(num_bits, num_bits)
    for i in range(num_bits):
        if alice_bits[i] == 1:
            qc.x(i)
        if alice_bases[i] == 1:
            qc.h(i)
            
    bob_bases = np.random.randint(2, size=num_bits)
    
    for i in range(num_bits):
        if bob_bases[i] == 1:
            qc.h(i)
        qc.measure(i, i)
        
    simulator = AerSimulator()
    result = simulator.run(qc, shots=1, memory=True).result()
    measured_bits_str = result.get_memory()[0]
    
    measured_bits = [int(bit) for bit in reversed(measured_bits_str)]
    
    sifted_key = []
    for i in range(num_bits):
        if alice_bases[i] == bob_bases[i]:
            sifted_key.append(measured_bits[i])
            
    return "".join(map(str, sifted_key))

def encrypt_decrypt_message(message, key):
    """
    Symmetric encryption using XOR and the generated key.
    """
    msg_bits = ''.join(format(ord(c), '08b') for c in message)
    
    if len(key) < len(msg_bits):
        key = (key * (len(msg_bits) // len(key) + 1))[:len(msg_bits)]
    elif len(key) > len(msg_bits):
        key = key[:len(msg_bits)]
        
    encrypted_bits = ''.join(str(int(m) ^ int(k)) for m, k in zip(msg_bits, key))
    decrypted_bits = ''.join(str(int(e) ^ int(k)) for e, k in zip(encrypted_bits, key))
    
    decrypted_chars = [chr(int(decrypted_bits[i:i+8], 2)) for i in range(0, len(decrypted_bits), 8)]
    decrypted_message = ''.join(decrypted_chars)
    
    return encrypted_bits, decrypted_message
