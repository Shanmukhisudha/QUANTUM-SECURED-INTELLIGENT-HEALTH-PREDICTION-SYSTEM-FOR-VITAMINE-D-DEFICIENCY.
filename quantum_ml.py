import numpy as np
from qiskit.circuit.library import ZZFeatureMap
from qiskit.primitives import Sampler
from qiskit_machine_learning.kernels import FidelityQuantumKernel
from qiskit_machine_learning.algorithms import QSVC
import time
import warnings
warnings.filterwarnings('ignore')

def train_quantum_model(X_train, X_test, y_train, y_test):
    num_features = X_train.shape[1]
    
    # Create Feature Map
    feature_map = ZZFeatureMap(feature_dimension=num_features, reps=2, entanglement='linear')
    
    # Create Quantum Kernel
    sampler = Sampler()
    quantum_kernel = FidelityQuantumKernel(feature_map=feature_map)
    
    # Define QSVC
    qsvc = QSVC(quantum_kernel=quantum_kernel)
    
    # Train
    start_time = time.time()
    qsvc.fit(X_train, y_train)
    train_time = time.time() - start_time
    
    # Evaluate
    score_train = qsvc.score(X_train, y_train)
    score_test = qsvc.score(X_test, y_test)
    
    return {
        'model': qsvc,
        'train_acc': score_train,
        'test_acc': score_test,
        'train_time': train_time
    }
