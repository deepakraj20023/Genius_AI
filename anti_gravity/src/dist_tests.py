
import pandas as pd

DATASET_PATH = 'dataset/train.csv'
TEST_COLS = ['Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5']

def dist_analysis():
    df = pd.read_csv(DATASET_PATH)
    for col in TEST_COLS:
        print(f"\n--- {col} Distribution ---")
        print(df[col].value_counts(dropna=False))

if __name__ == "__main__":
    dist_analysis()
