
import joblib
import os
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import label_binarize
import sys

# Add src to path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)
from preprocessing import DatasetPreprocessor

MODELS_DIR = os.path.join(os.path.dirname(BASE_DIR), 'models')
DATASET_PATH = os.path.join(os.path.dirname(os.path.dirname(BASE_DIR)), 'dataset', 'train.csv')

def evaluate_model(clf, X, y, classes):
    y_pred = clf.predict(X)
    y_proba = clf.predict_proba(X)
    
    acc = accuracy_score(y, y_pred)
    prec = precision_score(y, y_pred, average='macro', zero_division=0)
    rec = recall_score(y, y_pred, average='macro', zero_division=0)
    f1 = f1_score(y, y_pred, average='macro', zero_division=0)
    
    y_test_bin = label_binarize(y, classes=range(len(classes)))
    auc = roc_auc_score(y_test_bin, y_proba, average='macro', multi_class='ovr')
    
    return {
        "Accuracy": acc,
        "Precision": prec,
        "Recall": rec,
        "F1": f1,
        "ROC-AUC": auc
    }

def main():
    print("Loading artifacts...")
    model = joblib.load(os.path.join(MODELS_DIR, 'ensemble_model.pkl'))
    preprocessor = joblib.load(os.path.join(MODELS_DIR, 'preprocessor.pkl'))
    le = joblib.load(os.path.join(MODELS_DIR, 'label_encoder.pkl'))
    
    print(f"Ensemble type: {type(model)}")
    print(f"Estimators in ensemble: {model.estimators}")
    
    print("Loading data...")
    df = pd.read_csv(DATASET_PATH)
    target_col = preprocessor.target_column
    selected_diseases = list(le.classes_)
    df = df[df[target_col].isin(selected_diseases)]
    
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42, stratify=df[target_col])
    
    X_test = preprocessor.transform(test_df)
    y_test = le.transform(test_df[target_col])
    
    results = {}
    
    # Evaluate Ensemble
    print("Evaluating Ensemble...")
    results["Ensemble"] = evaluate_model(model, X_test, y_test, le.classes_)
    
    # Evaluate Components
    for name, clf in model.named_estimators_.items():
        print(f"Evaluating {name}...")
        results[name] = evaluate_model(clf, X_test, y_test, le.classes_)
        
    print("\nFINAL METRICS:")
    import json
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
