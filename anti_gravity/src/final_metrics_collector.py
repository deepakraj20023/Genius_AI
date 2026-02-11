
import joblib
import os
import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import label_binarize
from sklearn.linear_model import LogisticRegression
import sys

# Setup paths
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
        "Accuracy": round(acc, 4),
        "Precision": round(prec, 4),
        "Recall": round(rec, 4),
        "F1": round(f1, 4),
        "ROC-AUC": round(auc, 4)
    }

def main():
    print("Loading artifacts...")
    model = joblib.load(os.path.join(MODELS_DIR, 'ensemble_model.pkl'))
    preprocessor = joblib.load(os.path.join(MODELS_DIR, 'preprocessor.pkl'))
    le = joblib.load(os.path.join(MODELS_DIR, 'label_encoder.pkl'))
    
    print("Loading data...")
    df = pd.read_csv(DATASET_PATH)
    target_col = preprocessor.target_column
    selected_diseases = list(le.classes_)
    df_filtered = df[df[target_col].isin(selected_diseases)].copy()
    
    X = preprocessor.transform(df_filtered)
    y = le.transform(df_filtered[target_col])
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    results = {}
    
    # Evaluate Ensemble
    print("Evaluating Ensemble...")
    results["Ensemble"] = evaluate_model(model, X_test, y_test, le.classes_)
    
    # Evaluate Components from Ensemble
    for name, clf in model.named_estimators_.items():
        name_map = {"rf": "Random Forest", "xgb": "XGBoost"}
        display_name = name_map.get(name, name)
        print(f"Evaluating {display_name}...")
        results[display_name] = evaluate_model(clf, X_test, y_test, le.classes_)
        
    # Train and Evaluate Logistic Regression (since it was removed from ensemble)
    print("Training and Evaluating Logistic Regression...")
    lr = LogisticRegression(max_iter=1000, random_state=42, multi_class='ovr')
    lr.fit(X_train, y_train)
    results["Logistic Regression"] = evaluate_model(lr, X_test, y_test, le.classes_)
    
    print("\n" + "="*50)
    print("DATASET INFORMATION")
    print("="*50)
    print(f"Name: Genetic Disorder Prediction Dataset")
    print(f"Source: dataset/train.csv")
    print(f"Total Samples (Original): {len(df)}")
    print(f"Total Samples (Filtered for 6 classes): {len(df_filtered)}")
    print(f"Features (After Preprocessing): {X.shape[1]}")
    print(f"Classes ({len(selected_diseases)}): {', '.join(selected_diseases)}")
    print(f"Split: 80% Train ({len(X_train)}), 20% Test ({len(X_test)})")
    
    print("\n" + "="*50)
    print("MODEL PERFORMANCE (TEST SET)")
    print("="*50)
    print(f"{'Model':<20} | {'Acc':<6} | {'Prec':<6} | {'Rec':<6} | {'F1':<6} | {'AUC':<6}")
    print("-" * 65)
    for model_name in ["Logistic Regression", "Random Forest", "XGBoost", "Ensemble"]:
        m = results[model_name]
        print(f"{model_name:<20} | {m['Accuracy']:.4f} | {m['Precision']:.4f} | {m['Recall']:.4f} | {m['F1']:.4f} | {m['ROC-AUC']:.4f}")

if __name__ == "__main__":
    main()
