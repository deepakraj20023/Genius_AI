
import json
import os

filepath = 'model_accuracies.json'
try:
    with open(filepath, 'r', encoding='utf-16le') as f:
        content = f.read()
        # Find the start of the JSON block
        json_start = content.find('{')
        if json_start != -1:
            json_str = content[json_start:]
            data = json.loads(json_str)
            
            print("| Model Name | Accuracy | Precision | Recall | F1 Score | ROC-AUC |")
            print("| :--- | :--- | :--- | :--- | :--- | :--- |")
            for model, metrics in data.items():
                print(f"| **{model}** | {metrics['Accuracy']:.2%} | {metrics['Precision']:.2%} | {metrics['Recall']:.2%} | {metrics['F1']:.2%} | {metrics['ROC-AUC']:.2%} |")
        else:
            print("No JSON found")
except Exception as e:
    print(f"Error: {e}")
