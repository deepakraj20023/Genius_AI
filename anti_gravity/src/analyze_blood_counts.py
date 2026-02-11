
import pandas as pd

DATASET_PATH = 'dataset/train.csv'
COLS = ['Blood cell count (mcL)', 'White Blood cell count (thousand per microliter)']

def analyze_counts():
    df = pd.read_csv(DATASET_PATH)
    print("--- Statistical Ranges for Blood Counts ---")
    stats = df[COLS].describe()
    print(stats)
    
    # Also check per disease as it might vary
    target_diseases = [
        "Leigh syndrome", "Mitochondrial myopathy", "Cystic fibrosis", 
        "Tay-Sachs", "Hemochromatosis", "Alzheimer's"
    ]
    df_filtered = df[df['Disorder Subclass'].isin(target_diseases)]
    print("\n--- Means per Disease Subclass ---")
    print(df_filtered.groupby('Disorder Subclass')[COLS].mean())

if __name__ == "__main__":
    analyze_counts()
