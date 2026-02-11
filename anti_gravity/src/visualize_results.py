
import joblib
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, roc_curve, auc
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import label_binarize
import sys

# Setup paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)
from preprocessing import DatasetPreprocessor

MODELS_DIR = os.path.join(os.path.dirname(BASE_DIR), 'models')
DATASET_PATH = os.path.join(os.path.dirname(os.path.dirname(BASE_DIR)), 'dataset', 'train.csv')
ARTIFACT_DIR = r"C:\Users\dell\.gemini\antigravity\brain\7f9c3d9e-1028-4b4c-b7d2-41649b031ed4"

def plot_confusion_matrix(y_true, y_pred, classes, title, filename):
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=classes, yticklabels=classes)
    plt.title(f'Confusion Matrix: {title}')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.tight_layout()
    plt.savefig(os.path.join(ARTIFACT_DIR, filename))
    plt.close()

def plot_roc_curves(clf, X, y, classes, title, filename):
    y_test_bin = label_binarize(y, classes=range(len(classes)))
    y_score = clf.predict_proba(X)
    
    plt.figure(figsize=(10, 8))
    
    for i in range(len(classes)):
        fpr, tpr, _ = roc_curve(y_test_bin[:, i], y_score[:, i])
        roc_auc = auc(fpr, tpr)
        plt.plot(fpr, tpr, lw=2, label=f'{classes[i]} (AUC = {roc_auc:.2f})')
        
    plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title(f'ROC Curves: {title}')
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(os.path.join(ARTIFACT_DIR, filename))
    plt.close()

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
    
    _, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Ensemble Plots
    print("Generating Ensemble plots...")
    y_pred = model.predict(X_test)
    plot_confusion_matrix(y_test, y_pred, le.classes_, "Ensemble Model", "ensemble_cm.png")
    plot_roc_curves(model, X_test, y_test, le.classes_, "Ensemble Model", "ensemble_roc.png")
    
    print(f"Visualizations saved to {ARTIFACT_DIR}")

if __name__ == "__main__":
    main()
