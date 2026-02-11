
import joblib
import os
import sys

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)
from preprocessing import DatasetPreprocessor

MODELS_DIR = os.path.join(BASE_DIR, '..', 'models')

def inspect_artifacts():
    try:
        preprocessor_path = os.path.join(MODELS_DIR, 'preprocessor.pkl')
        print(f"Loading preprocessor from {preprocessor_path}")
        preprocessor = joblib.load(preprocessor_path)
        
        print(f"Type: {type(preprocessor)}")
        print(f"Numeric Features: {preprocessor.numeric_features}")
        print(f"Categorical Features: {preprocessor.categorical_features}")
        print(f"Target Column: {preprocessor.target_column}")
        
        le_path = os.path.join(MODELS_DIR, 'label_encoder.pkl')
        print(f"\nLoading label encoder from {le_path}")
        le = joblib.load(le_path)
        print(f"Classes: {le.classes_}")
        
        model_path = os.path.join(MODELS_DIR, 'ensemble_model.pkl')
        print(f"\nLoading model from {model_path}")
        model = joblib.load(model_path)
        print(f"Model type: {type(model)}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    inspect_artifacts()
