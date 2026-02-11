
import pandas as pd
import joblib
import os
import sys

# Setup paths
BASE_DIR = os.path.abspath("anti_gravity/src")
sys.path.append(BASE_DIR)
from preprocessing import DatasetPreprocessor

MODELS_DIR = "anti_gravity/models"
BATCH_FILE = "debug_batch.csv"

def debug():
    print("1. Loading models...")
    try:
        model = joblib.load(os.path.join(MODELS_DIR, 'ensemble_model.pkl'))
        preprocessor = joblib.load(os.path.join(MODELS_DIR, 'preprocessor.pkl'))
        le = joblib.load(os.path.join(MODELS_DIR, 'label_encoder.pkl'))
        print("✅ Models loaded.")
    except Exception as e:
        print(f"❌ Failed to load models: {e}")
        return

    print("2. Loading batch file...")
    try:
        df = pd.read_csv(BATCH_FILE)
        print(f"✅ Loaded {len(df)} rows. Columns: {df.columns.tolist()}")
    except Exception as e:
        print(f"❌ Failed to read CSV: {e}")
        return

    print("3. Preprocessing...")
    try:
        X = preprocessor.transform(df)
        print(f"✅ Transformed shape: {X.shape}")
    except Exception as e:
        print(f"❌ Preprocessing failed: {e}")
        import traceback
        traceback.print_exc()
        return

    print("4. Predicting...")
    try:
        preds = model.predict(X)
        classes = le.inverse_transform(preds)
        print(f"✅ Predictions: {classes[:5]}")
    except Exception as e:
        print(f"❌ Prediction failed: {e}")
        import traceback
        traceback.print_exc()
        return

if __name__ == "__main__":
    debug()
