
import joblib
import os
import sys

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)
from preprocessing import DatasetPreprocessor

MODELS_DIR = os.path.join(BASE_DIR, '..', 'models')

def inspect_preprocessor():
    try:
        preprocessor_path = os.path.join(MODELS_DIR, 'preprocessor.pkl')
        print(f"Loading preprocessor from {preprocessor_path}")
        preprocessor = joblib.load(preprocessor_path)
        
        print(f"Type: {type(preprocessor)}")
        print(f"Numeric Features ({len(preprocessor.numeric_features)}): {preprocessor.numeric_features}")
        print(f"Categorical Features ({len(preprocessor.categorical_features)}): {preprocessor.categorical_features}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    inspect_preprocessor()
