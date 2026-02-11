
import pandas as pd

DATASET_PATH = 'dataset/train.csv'
TARGET_COL = 'Disorder Subclass'
TEST_COLS = ['Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5']

def cross_tab_analysis():
    df = pd.read_csv(DATASET_PATH)
    target_diseases = [
        "Leigh syndrome", "Mitochondrial myopathy", "Cystic fibrosis", 
        "Tay-Sachs", "Hemochromatosis", "Alzheimer's"
    ]
    df = df[df[TARGET_COL].isin(target_diseases)]
    
    for col in TEST_COLS:
        print(f"\n--- Cross-tab: {col} vs {TARGET_COL} ---")
        # Relative frequency (normalized per disease)
        ct = pd.crosstab(df[TARGET_COL], df[col], normalize='index')
        print(ct)

if __name__ == "__main__":
    cross_tab_analysis()
