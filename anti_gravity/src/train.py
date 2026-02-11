import pandas as pd
import numpy as np
import joblib
import os
import json
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, accuracy_score
from imblearn.over_sampling import SMOTE
from preprocessing import DatasetPreprocessor

# Setup paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, '..', 'dataset', 'train.csv')
MODELS_DIR = os.path.join(BASE_DIR, 'models')
os.makedirs(MODELS_DIR, exist_ok=True)

TARGET_COL = 'Disorder Subclass'
SELECTED_DISEASES = [
    "Leigh syndrome",
    "Mitochondrial myopathy",
    "Cystic fibrosis",
    "Tay-Sachs",
    "Hemochromatosis",
    "Alzheimer's"
]

def load_and_filter_data():
    print(f"Loading data from {DATASET_PATH}...")
    df = pd.read_csv(DATASET_PATH)
    
    # Filter targets
    if TARGET_COL not in df.columns:
        raise ValueError(f"Target column {TARGET_COL} not found")
        
    df_filtered = df[df[TARGET_COL].isin(SELECTED_DISEASES)].copy()
    print(f"Filtered data shape: {df_filtered.shape}")
    print(f"Class distribution:\n{df_filtered[TARGET_COL].value_counts()}")
    return df_filtered

def train_models():
    # 1. Load Data
    df = load_and_filter_data()
    
    # 2. Preprocess Features
    print("Preprocessing...")
    # Drop noise and leakage columns
    drop_cols = [
        'Patient First Name', 'Family Name', 'Father\'s name', 
        'Institute Name', 'Location of Institute'
    ]
    preprocessor = DatasetPreprocessor(target_column=TARGET_COL, drop_columns=drop_cols)
    preprocessor.fit(df)
    X = preprocessor.transform(df)
    
    # 3. Encode Labels
    le = LabelEncoder()
    y = le.fit_transform(df[TARGET_COL])
    print(f"Classes: {le.classes_}")
    
    # Save Preprocessor and Label Encoder
    joblib.dump(preprocessor, os.path.join(MODELS_DIR, 'preprocessor.pkl'))
    joblib.dump(le, os.path.join(MODELS_DIR, 'label_encoder.pkl'))
    
    # 4. Split
    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    
    # 5. Apply SMOTE (Balancing Data)
    print("Applying SMOTE to balance training data...")
    smote = SMOTE(random_state=42)
    X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)
    print(f"Resampled training shape: {X_train_resampled.shape}")
    
    # 6. Define Tuned Models
    print("Initializing models with improved hyperparameters...")
    
    # Random Forest - Balanced
    clf_rf = RandomForestClassifier(
        n_estimators=100, 
        max_depth=20,
        min_samples_split=2,
        min_samples_leaf=1,
        bootstrap=False,
        random_state=42, 
        n_jobs=-1
    )
    
    # XGBoost - Balanced
    clf_xgb = XGBClassifier(
        n_estimators=100,
        max_depth=8,
        learning_rate=0.1, 
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric='mlogloss',
        use_label_encoder=False,
        random_state=42,
        n_jobs=-1
    )
    
    # 7. Ensemble (Voting)
    print("Training Ensemble Model...")
    # Removing LogisticRegression as it often drags down accuracy in complex non-linear medical data
    eclf = VotingClassifier(
        estimators=[
            ('rf', clf_rf), 
            ('xgb', clf_xgb)
        ], 
        voting='soft',
        weights=[1, 2] # Giving more weight to XGBoost
    )
    
    eclf.fit(X_train_resampled, y_train_resampled)
    
    # 8. Evaluate
    print("Evaluating...")
    y_pred = eclf.predict(X_test)
    
    acc = accuracy_score(y_test, y_pred)
    print(f"\n✨ NEW ACCURACY: {acc:.4f} ({acc:.2%})")
    
    report = classification_report(y_test, y_pred, target_names=le.classes_, output_dict=True)
    
    # Save Model
    joblib.dump(eclf, os.path.join(MODELS_DIR, 'ensemble_model.pkl'))
    print("✅ Improved model saved.")
    
    # Generate HTML Report
    generate_report(report, acc, le.classes_)

def generate_report(report_dict, accuracy, class_names):
    html_content = f"""
    <html>
    <head><title>Model Evaluation Report</title></head>
    <body>
    <h1>Model Evaluation Report</h1>
    <h2>Overall Accuracy: {accuracy:.2%}</h2>
    <table border="1">
        <tr>
            <th>Disease</th>
            <th>Precision</th>
            <th>Recall</th>
            <th>F1-Score</th>
            <th>Support</th>
        </tr>
    """
    
    for cls in class_names:
        metrics = report_dict.get(cls, {})
        html_content += f"""
        <tr>
            <td>{cls}</td>
            <td>{metrics.get('precision', 0):.2f}</td>
            <td>{metrics.get('recall', 0):.2f}</td>
            <td>{metrics.get('f1-score', 0):.2f}</td>
            <td>{metrics.get('support', 0)}</td>
        </tr>
        """
        
    html_content += "</table></body></html>"
    
    with open(os.path.join(BASE_DIR, 'evaluation_report.html'), 'w') as f:
        f.write(html_content)
    print("Report saved to evaluation_report.html")

if __name__ == "__main__":
    try:
        train_models()
    except Exception as e:
        print(f"Error during training: {e}")
