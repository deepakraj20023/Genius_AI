
import pandas as pd
import json

df = pd.read_csv('dataset/train.csv')
diseases = ["Leigh syndrome", "Cystic fibrosis", "Alzheimer's"]
samples = {}

for d in diseases:
    row = df[df['Disorder Subclass'] == d].iloc[0].to_dict()
    # Clean up for readability
    samples[d] = {k: v for k, v in row.items() if pd.notna(v)}

print(json.dumps(samples, indent=2))
