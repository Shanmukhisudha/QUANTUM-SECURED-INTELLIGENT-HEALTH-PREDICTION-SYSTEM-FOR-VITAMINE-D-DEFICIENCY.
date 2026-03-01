# Quantum Healthcare Data Secure Classification

## Overview
This project explores the application of Quantum Computing in healthcare. Specifically, it uses Quantum Machine Learning (QML) to classify Vitamin D deficiency based on patient data, and it simulates a Quantum Key Distribution (QKD) protocol (BB84) to securely transmit the diagnostic results. The goal is to compare classical machine learning approaches with quantum algorithms and demonstrate theoretically unbreakable secure data transmission.

## Basic Terminology
* **Quantum Machine Learning (QML):** An intersection of quantum computing and machine learning. It explores how to devise and implement quantum software that could enable machine learning that is faster than that of classical computers.
* **Qubit (Quantum Bit):** The basic unit of quantum information. Unlike a classical bit which is strictly 0 or 1, a qubit can exist in a superposition of both states simultaneously.
* **QSVC (Quantum Support Vector Classifier):** A quantum version of the classical SVM. It uses a quantum kernel (evaluated on a quantum computer or simulator) to map classical data into a high-dimensional quantum Hilbert space to find a separating hyperplane for classification.
* **Feature Map (ZZFeatureMap):** A quantum circuit used to encode classical data into a quantum state. The `ZZFeatureMap` is commonly used to create complex entanglement between features, which can sometimes provide a quantum advantage.
* **BB84 Protocol:** The first Quantum Key Distribution scheme, developed by Bennett and Brassard in 1984. It allows two parties (usually called Alice and Bob) to securely establish a shared secret key by transmitting quantum states. Security is guaranteed by the fundamental laws of quantum mechanics—specifically, that measuring a quantum system inherently disturbs it, completely revealing any eavesdropper.
* **Sifted Key:** The raw cryptographic key generated in QKD after Alice and Bob publicly compare their chosen measurement bases and discard the bits where they used different bases.

## Prerequisites
Ensure you have Python installed (preferably version 3.8+). You will need the following libraries to run the code:
```bash
pip install qiskit qiskit-machine-learning scikit-learn pandas matplotlib
```

## Project Structure
* `data_handler.py`: Loads the `vitamind.csv` dataset, selects relevant features (Age, BMI, Sun Exposure, Vitamin D Intake), encodes text labels, and scales the features using `MinMaxScaler` for quantum encoding.
* `classical_ml.py`: Trains classical baseline models (Support Vector Machine and Random Forest) to establish a performance benchmark.
* `quantum_ml.py`: Builds and trains the Quantum Support Vector Classifier (QSVC) using Qiskit's `FidelityQuantumKernel` and the `ZZFeatureMap`.
* `bb84_qkd.py`: Simulates the BB84 protocol to generate a secure random encryption key and provides symmetric XOR encryption/decryption functions.
* `main.py`: The main entry point that orchestrates data loading, model training, accuracy comparisons, and the secure message transmission flow.

## Step-by-Step Execution Process
1. **Prepare the Data:** Ensure `vitamind.csv` is located in the same directory as the Python scripts.
2. **Run the Main Script:** Execute the following command in your terminal:
   ```bash
   python main.py
   ```
3. **Execution Flow (What happens under the hood):**
   * **Data Preprocessing:** The application loads 50 records and selects 4 primary features. These features are normalized to fit within the range $[0, \pi]$, which is the optimal format for phase-encoding angles in the quantum feature map.
   * **Classical Training:** It quickly trains standard SVM and Random Forest models and outputs their test set accuracies.
   * **Quantum Training:** It configures the QSVC with 4 qubits. It computes the quantum kernel matrix by simulating quantum circuits. This step trains the quantum model and outputs the accuracy and training time. (Note: Quantum simulation is computationally intensive and takes slightly longer than classical training).
   * **Visualization:** It generates a bar chart comparing the accuracy bounds of the 3 models and saves it locally as `accuracy_comparison.png`.
   * **Secure Transmission:** The script takes a sample from the test set, predicts its class ("Deficient" or "Normal") using the quantum model, and then invokes the BB84 simulation. Alice generates random bits and bases, Bob measures them, and they distill a secure 256-bit symmetric key. This key is used to encrypt the diagnosis into a binary payload, transmit it over the simulated channel, and decrypt it precisely on Bob's end.

## Results
When executing the code, you will observe terminal output similar to the following:
* **Classical Accuracies:** Typically between 80% to 100% on the small sample test set for SVM and Random Forest.
* **Quantum Accuracy:** The test accuracy of the QSVC. In empirical tests on this dataset, the QSVC performs extremely competitively, often matching or slightly exceeding classical bounds due to its handling of complex feature geometry.
* **BB84 Simulation:** You will see the raw generated sifted key string, the encrypted binary payload of the actual diagnosis text, and the successfully decrypted message at the destination node.
* **Visual Output:** An `accuracy_comparison.png` image file is generated in your project folder, providing a clear visual contrast of model performances.

By combining QML for advanced pattern recognition with QKD for unbreakable encryption, this project successfully demonstrates a conceptual end-to-end futuristic approach to handling sensitive medical AI data.
