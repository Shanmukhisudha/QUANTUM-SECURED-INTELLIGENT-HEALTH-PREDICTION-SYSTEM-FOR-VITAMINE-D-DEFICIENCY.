import data_handler
import classical_ml
import quantum_ml
import bb84_qkd
import matplotlib.pyplot as plt

def plot_accuracies(classical_results, quantum_results):
    models = list(classical_results.keys()) + ['QSVC (Quantum)']
    accuracies = [classical_results[m]['accuracy'] for m in classical_results] + [quantum_results['test_acc']]
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(models, accuracies, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
    plt.ylim(0, 1.1)
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.02, f'{yval:.3f}', ha='center', va='bottom', fontweight='bold')
    
    plt.ylabel('Accuracy')
    plt.title('Classical vs Quantum ML Performance (Vitamin D Deficiency)')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig('accuracy_comparison.png')
    print("Saved accuracy comparison graph as 'accuracy_comparison.png'.")

def main():
    print("==================================================")
    print(" QUANTUM HEALTHCARE DATA SECURE CLASSIFICATION")
    print("==================================================\n")
    
    print("[1] Data Preprocessing...")
    X_train, X_test, y_train, y_test, scaler = data_handler.load_and_preprocess_data('vitamind.csv')
    print(f"    Data loaded and 4 features mapped to Hilbert space.")
    print(f"    Train size: {X_train.shape[0]}, Test size: {X_test.shape[0]}\n")
    
    print("[2] Classical Machine Learning Models...")
    classical_results = classical_ml.train_classical_models(X_train, X_test, y_train, y_test)
    for model, res in classical_results.items():
        print(f"    {model} Test Accuracy: {res['accuracy']:.4f}")
    print()
        
    print("[3] Quantum Machine Learning (QSVC)...")
    print("    Training Quantum model... please wait.")
    quantum_results = quantum_ml.train_quantum_model(X_train, X_test, y_train, y_test)
    print(f"    QSVC Training Accuracy: {quantum_results['train_acc']:.4f}")
    print(f"    QSVC Test Accuracy: {quantum_results['test_acc']:.4f}")
    print(f"    Training Time: {quantum_results['train_time']:.2f} seconds\n")
    
    print("[4] Generating Visualizations...")
    plot_accuracies(classical_results, quantum_results)
    print()
    
    print("[5] Quantum Cryptography Secure Transmission (BB84)...")
    sample_idx = 0
    test_sample = X_test[sample_idx].reshape(1, -1)
    
    predicted_class = quantum_results['model'].predict(test_sample)[0]
    diagnosis = "Deficient" if predicted_class == 1 else "Normal"
    
    message = f"Diagnosis Result: {diagnosis}"
    print(f"    Message to transmit: '{message}'")
    
    print("    Generating 256-bit Secure Key via BB84 Protocol...")
    bb84_key = bb84_qkd.generate_bb84_key(num_bits=256)
    print(f"    Sifted Key (length {len(bb84_key)} bits): {bb84_key[:40]}...")
    
    encrypted, decrypted = bb84_qkd.encrypt_decrypt_message(message, bb84_key)
    print(f"    Encrypted Payload (Binary): {encrypted[:64]}...")
    print(f"    Decrypted at Receiver: '{decrypted}'")
    print("\nProcess Complete!")

if __name__ == "__main__":
    main()
