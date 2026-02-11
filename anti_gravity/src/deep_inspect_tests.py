
import pandas as pd
import numpy as np

DATASET_PATH = 'dataset/train.csv'
TEST_COLS = ['Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5']

def deep_inspect():
    df = pd.read_csv(DATASET_PATH)
    for col in TEST_COLS:
        print(f"\n--- {col} ---")
        print(f"Data Type: {df[col].dtype}")
        print(f"Null Count: {df[col].isnull().sum()} ({df[col].isnull().mean():.1%})")
        print(f"Unique Values Sample: {df[col].unique()[:10]}")
        if df[col].dtype != object:
            print(f"Mean: {df[col].mean():.4f}, Std: {df[col].std():.4f}")

if __name__ == "__main__":
    deep_inspect()
