
import pandas as pd
import numpy as np
import os

DATASET_PATH = 'dataset/train.csv'
TARGET_COL = 'Disorder Subclass'
TEST_COLS = ['Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5']

def analyze_tests():
    if not os.path.exists(DATASET_PATH):
        print(f"Dataset not found at {DATASET_PATH}")
        return

    df = pd.read_csv(DATASET_PATH)
    
    # Filter for the 6 target diseases
    target_diseases = [
        "Leigh syndrome", "Mitochondrial myopathy", "Cystic fibrosis", 
        "Tay-Sachs", "Hemochromatosis", "Alzheimer's"
    ]
    df = df[df[TARGET_COL].isin(target_diseases)]
    
    # Basic Stats
    print("--- Basic Stats for Tests ---")
    print(df[TEST_COLS].describe())
    
    # Correlation with Target (Grouped Mean)
    print("\n--- Mean Values per Disease ---")
    means = df.groupby(TARGET_COL)[TEST_COLS].mean()
    print(means)
    
    # Normalized importance (Std Dev across means)
    print("\n--- Sensitivity analysis (Variance of means across diseases) ---")
    sensitivity = means.std()
    print(sensitivity.sort_values(ascending=False))

if __name__ == "__main__":
    analyze_tests()
