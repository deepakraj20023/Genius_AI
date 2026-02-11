
import os
import sys
import joblib

# Replicate main.py's path logic
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) # src/
sys.path.append(BASE_DIR)

print(f"PYTHONPATH: {sys.path}")

try:
    import preprocessing
    print(f"Imported preprocessing from: {preprocessing.__file__}")
    from preprocessing import DatasetPreprocessor
    print(f"Successfully imported DatasetPreprocessor: {DatasetPreprocessor}")
except Exception as e:
    print(f"Failed to import preprocessing correctly: {e}")

MODELS_DIR = os.path.join(BASE_DIR, '..', 'models')

def try_load():
    try:
        preprocessor_path = os.path.join(MODELS_DIR, 'preprocessor.pkl')
        print(f"Loading preprocessor from {preprocessor_path}...")
        preprocessor = joblib.load(preprocessor_path)
        print("Success!")
        print(f"Numeric Features: {len(preprocessor.numeric_features)}")
    except Exception as e:
        print(f"FATAL ERROR during load: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    try_load()
