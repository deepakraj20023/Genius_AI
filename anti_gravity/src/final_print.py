
import json
import os

filepath = 'model_accuracies.json'
try:
    with open(filepath, 'r', encoding='utf-16le') as f:
        content = f.read()
        json_start = content.find('{')
        if json_start != -1:
            data = json.loads(content[json_start:])
            print("\nAccuracies:")
            for m, met in data.items():
                print(f"{m}: {met['Accuracy']:.4f} (ROC: {met['ROC-AUC']:.4f})")
except Exception as e:
    print(f"Error: {e}")
