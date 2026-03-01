from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def train_classical_models(X_train, X_test, y_train, y_test):
    results = {}
    
    # SVM
    svm_clf = SVC(kernel='rbf', random_state=42)
    svm_clf.fit(X_train, y_train)
    svm_pred = svm_clf.predict(X_test)
    svm_acc = accuracy_score(y_test, svm_pred)
    results['SVM'] = {'accuracy': svm_acc, 'model': svm_clf}
    
    # Random Forest
    rf_clf = RandomForestClassifier(n_estimators=50, random_state=42)
    rf_clf.fit(X_train, y_train)
    rf_pred = rf_clf.predict(X_test)
    rf_acc = accuracy_score(y_test, rf_pred)
    results['Random Forest'] = {'accuracy': rf_acc, 'model': rf_clf}
    
    return results
