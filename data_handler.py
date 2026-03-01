import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

def load_and_preprocess_data(filepath='vitamind.csv', test_size=0.2, random_state=42):
    # Load dataset
    df = pd.read_csv(filepath)
    
    # Select 4 features for 4-qubit quantum model
    features = ['Age', 'BMI', 'Sun_Exposure_Hours_Per_Week', 'Vitamin_D_Intake_mcg_Per_Day']
    X = df[features]
    
    # Encode target: Deficient -> 1, Normal -> 0
    y = df['Deficiency_Status'].apply(lambda x: 1 if x == 'Deficient' else 0).values
    
    # Scale features between 0 and pi for quantum feature map angles
    scaler = MinMaxScaler(feature_range=(0, np.pi))
    X_scaled = scaler.fit_transform(X)
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=test_size, random_state=random_state)
    
    return X_train, X_test, y_train, y_test, scaler
