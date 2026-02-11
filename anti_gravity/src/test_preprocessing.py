import pandas as pd
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from anti_gravity.src.preprocessing import DatasetPreprocessor, save_preprocessor

def test_preprocessing():
    print("Loading data...")
    df = pd.read_csv(r"C:\Users\dell\projectgeneius\dataset\train.csv")
    
    # Filter for the 6 target diseases to simulate actual training scenario
    target_diseases = [
        "Leigh syndrome",
        "Mitochondrial myopathy",
        "Cystic fibrosis",
        "Tay-Sachs",
        "Hemochromatosis",
        "Alzheimer's"
    ]
    
    # Standardize column name (assuming Disorder Subclass based on EDA)
    target_col = 'Disorder Subclass'
    
    if target_col not in df.columns:
        print(f"Error: {target_col} not found in dataset.")
        return

    # Filter df
    df_filtered = df[df[target_col].isin(target_diseases)].copy()
    print(f"Filtered dataset shape: {df_filtered.shape}")
    
    # Initialize Preprocessor
    preprocessor = DatasetPreprocessor(target_column=target_col)
    
    # Fit
    print("Fitting preprocessor...")
    preprocessor.fit(df_filtered)
    
    # Transform
    print("Transforming data...")
    X_processed = preprocessor.transform(df_filtered)
    
    print(f"Processed Data Shape: {X_processed.shape}")
    print(f"Feature Names: {preprocessor.get_feature_names()[:10]} ...")
    
    # Save
    os.makedirs(r"C:\Users\dell\projectgeneius\anti_gravity\models", exist_ok=True)
    save_path = r"C:\Users\dell\projectgeneius\anti_gravity\models\preprocessor.pkl"
    save_preprocessor(preprocessor, save_path)
    
    print("Test passed!")

if __name__ == "__main__":
    test_preprocessing()
