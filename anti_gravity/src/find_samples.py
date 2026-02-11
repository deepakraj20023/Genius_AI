
import pandas as pd

DATASET_PATH = 'dataset/train.csv'
TARGET_COL = 'Disorder Subclass'

def find_samples():
    df = pd.read_csv(DATASET_PATH)
    diseases = [
        "Leigh syndrome", "Mitochondrial myopathy", "Cystic fibrosis", 
        "Tay-Sachs", "Hemochromatosis", "Alzheimer's"
    ]
    
    samples = []
    for disease in diseases:
        subset = df[df[TARGET_COL] == disease]
        if not subset.empty:
            # Get a sample row as dict
            sample = subset.iloc[0].to_dict()
            samples.append(sample)
    
    for i, s in enumerate(samples):
        print(f"\n--- Sample {i+1}: {s[TARGET_COL]} ---")
        # Print key features for explanation later
        keys = ['Patient Age', 'Genes in mother\'s side', 'Inherited from father', 'Respiratory Rate (breaths/min)', 'Heart Rate (rates/min', 'Test 4', 'Test 5', 'Blood test result', 'Symptom 1', 'Symptom 2']
        for k in keys:
            print(f"{k}: {s.get(k)}")

if __name__ == "__main__":
    find_samples()
