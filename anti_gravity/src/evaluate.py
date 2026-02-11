"""
Model Evaluation Script
Generates comprehensive metrics for Classification and Regression models
"""

import pandas as pd
import numpy as np
import joblib
import os
import json
from datetime import datetime

# Classification Metrics
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix,
    roc_curve,
    precision_recall_curve
)

# Regression Metrics (for future use)
from sklearn.metrics import (
    r2_score,
    mean_squared_error,
    mean_absolute_error
)

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import label_binarize

# Paths - Fixed for Windows
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)  # anti_gravity folder
ROOT_DIR = os.path.dirname(PROJECT_DIR)  # projectgeneius folder
MODELS_DIR = os.path.join(PROJECT_DIR, 'models')
DATASET_PATH = os.path.join(ROOT_DIR, 'dataset', 'train.csv')  # dataset is in root
OUTPUT_DIR = os.path.join(PROJECT_DIR, 'evaluation')

# Debug path info
print(f"Project Dir: {PROJECT_DIR}")
print(f"Models Dir: {MODELS_DIR}")
print(f"Dataset: {DATASET_PATH}")
print(f"Dataset exists: {os.path.exists(DATASET_PATH)}")

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_artifacts():
    """Load trained model and preprocessor"""
    print("Loading model artifacts...")
    
    import sys
    sys.path.append(BASE_DIR)
    from preprocessing import DatasetPreprocessor
    
    model = joblib.load(os.path.join(MODELS_DIR, 'ensemble_model.pkl'))
    preprocessor = joblib.load(os.path.join(MODELS_DIR, 'preprocessor.pkl'))
    label_encoder = joblib.load(os.path.join(MODELS_DIR, 'label_encoder.pkl'))
    
    return model, preprocessor, label_encoder

def prepare_data(preprocessor, label_encoder):
    """Prepare test data for evaluation"""
    print("Preparing data...")
    
    df = pd.read_csv(DATASET_PATH)
    
    # Filter for target diseases
    target_col = preprocessor.target_column
    selected_diseases = list(label_encoder.classes_)
    df = df[df[target_col].isin(selected_diseases)]
    
    # Split data (use same random state as training for consistency)
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42, stratify=df[target_col])
    
    # Transform
    X_test = preprocessor.transform(test_df)
    y_test = label_encoder.transform(test_df[target_col])
    
    return X_test, y_test, test_df

def evaluate_classification(model, X_test, y_test, label_encoder):
    """
    Compute all classification metrics:
    - Accuracy
    - Precision (macro, micro, weighted)
    - Recall (macro, micro, weighted)
    - F1 Score (macro, micro, weighted)
    - AUC-ROC (One-vs-Rest)
    """
    print("\n" + "="*60)
    print("CLASSIFICATION METRICS EVALUATION")
    print("="*60)
    
    # Predictions
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)
    
    classes = label_encoder.classes_
    n_classes = len(classes)
    
    results = {
        "evaluation_timestamp": datetime.now().isoformat(),
        "model_type": "Ensemble (VotingClassifier)",
        "num_classes": n_classes,
        "class_names": list(classes),
        "test_samples": len(y_test),
        "metrics": {}
    }
    
    # 1. ACCURACY
    accuracy = accuracy_score(y_test, y_pred)
    results["metrics"]["accuracy"] = round(accuracy, 4)
    print(f"\n📊 ACCURACY: {accuracy:.4f} ({accuracy*100:.2f}%)")
    
    # 2. PRECISION (multiple averaging methods)
    precision_macro = precision_score(y_test, y_pred, average='macro', zero_division=0)
    precision_micro = precision_score(y_test, y_pred, average='micro', zero_division=0)
    precision_weighted = precision_score(y_test, y_pred, average='weighted', zero_division=0)
    
    results["metrics"]["precision"] = {
        "macro": round(precision_macro, 4),
        "micro": round(precision_micro, 4),
        "weighted": round(precision_weighted, 4)
    }
    print(f"\n🎯 PRECISION:")
    print(f"   Macro:    {precision_macro:.4f}")
    print(f"   Micro:    {precision_micro:.4f}")
    print(f"   Weighted: {precision_weighted:.4f}")
    
    # 3. RECALL (multiple averaging methods)
    recall_macro = recall_score(y_test, y_pred, average='macro', zero_division=0)
    recall_micro = recall_score(y_test, y_pred, average='micro', zero_division=0)
    recall_weighted = recall_score(y_test, y_pred, average='weighted', zero_division=0)
    
    results["metrics"]["recall"] = {
        "macro": round(recall_macro, 4),
        "micro": round(recall_micro, 4),
        "weighted": round(recall_weighted, 4)
    }
    print(f"\n🔍 RECALL:")
    print(f"   Macro:    {recall_macro:.4f}")
    print(f"   Micro:    {recall_micro:.4f}")
    print(f"   Weighted: {recall_weighted:.4f}")
    
    # 4. F1 SCORE (multiple averaging methods)
    f1_macro = f1_score(y_test, y_pred, average='macro', zero_division=0)
    f1_micro = f1_score(y_test, y_pred, average='micro', zero_division=0)
    f1_weighted = f1_score(y_test, y_pred, average='weighted', zero_division=0)
    
    results["metrics"]["f1_score"] = {
        "macro": round(f1_macro, 4),
        "micro": round(f1_micro, 4),
        "weighted": round(f1_weighted, 4)
    }
    print(f"\n⚖️ F1 SCORE:")
    print(f"   Macro:    {f1_macro:.4f}")
    print(f"   Micro:    {f1_micro:.4f}")
    print(f"   Weighted: {f1_weighted:.4f}")
    
    # 5. AUC-ROC (One-vs-Rest for multiclass)
    try:
        # Binarize labels for multi-class AUC
        y_test_bin = label_binarize(y_test, classes=range(n_classes))
        
        # Compute AUC for each class
        auc_scores = {}
        for i, class_name in enumerate(classes):
            if y_test_bin[:, i].sum() > 0:  # Only compute if class exists in test set
                auc = roc_auc_score(y_test_bin[:, i], y_proba[:, i])
                auc_scores[class_name] = round(auc, 4)
        
        # Compute macro and weighted AUC
        auc_macro = roc_auc_score(y_test_bin, y_proba, average='macro', multi_class='ovr')
        auc_weighted = roc_auc_score(y_test_bin, y_proba, average='weighted', multi_class='ovr')
        
        results["metrics"]["auc_roc"] = {
            "macro": round(auc_macro, 4),
            "weighted": round(auc_weighted, 4),
            "per_class": auc_scores
        }
        print(f"\n📈 AUC-ROC (One-vs-Rest):")
        print(f"   Macro:    {auc_macro:.4f}")
        print(f"   Weighted: {auc_weighted:.4f}")
        print(f"   Per-Class:")
        for cls, auc in auc_scores.items():
            print(f"      {cls}: {auc:.4f}")
            
    except Exception as e:
        print(f"\n⚠️ AUC-ROC could not be computed: {e}")
        results["metrics"]["auc_roc"] = {"error": str(e)}
    
    # 6. Per-Class Metrics
    print(f"\n📋 PER-CLASS CLASSIFICATION REPORT:")
    print("-" * 60)
    report = classification_report(y_test, y_pred, target_names=classes, zero_division=0)
    print(report)
    
    # Store per-class metrics
    report_dict = classification_report(y_test, y_pred, target_names=classes, output_dict=True, zero_division=0)
    results["per_class_metrics"] = report_dict
    
    # 7. Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    results["confusion_matrix"] = cm.tolist()
    
    print(f"\n🔢 CONFUSION MATRIX:")
    print("-" * 60)
    # Pretty print confusion matrix
    cm_df = pd.DataFrame(cm, index=classes, columns=classes)
    print(cm_df)
    
    return results

def evaluate_regression_metrics():
    """
    Template for regression metrics (for reference/future use)
    These would be used if this were a regression problem.
    """
    print("\n" + "="*60)
    print("REGRESSION METRICS (Template for reference)")
    print("="*60)
    
    # Example with dummy data
    y_true = np.array([3, -0.5, 2, 7])
    y_pred = np.array([2.5, 0.0, 2, 8])
    
    r2 = r2_score(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_true, y_pred)
    
    print(f"\n📊 R² Score:  {r2:.4f}")
    print(f"📉 MSE:       {mse:.4f}")
    print(f"📉 RMSE:      {rmse:.4f}")
    print(f"📉 MAE:       {mae:.4f}")
    
    return {
        "r2_score": round(r2, 4),
        "mse": round(mse, 4),
        "rmse": round(rmse, 4),
        "mae": round(mae, 4)
    }

def generate_html_report(results):
    """Generate a beautiful HTML report"""
    
    metrics = results["metrics"]
    
    html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Model Evaluation Report</title>
    <style>
        * {{ font-family: 'Segoe UI', Tahoma, sans-serif; }}
        body {{ background: linear-gradient(135deg, #f0f4ff, #fdf4ff); padding: 40px; }}
        .container {{ max-width: 1000px; margin: 0 auto; }}
        h1 {{ color: #3b82f6; text-align: center; font-size: 2.5rem; }}
        h2 {{ color: #6366f1; border-bottom: 2px solid #e0e7ff; padding-bottom: 10px; }}
        .card {{ background: white; border-radius: 16px; padding: 24px; margin: 20px 0; box-shadow: 0 4px 20px rgba(99,102,241,0.1); }}
        .metric {{ display: inline-block; background: linear-gradient(135deg, #3b82f6, #8b5cf6); color: white; padding: 20px 30px; border-radius: 12px; margin: 10px; text-align: center; }}
        .metric-value {{ font-size: 2rem; font-weight: bold; }}
        .metric-label {{ font-size: 0.9rem; opacity: 0.9; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #e2e8f0; }}
        th {{ background: #f0f4ff; color: #3b82f6; }}
        .timestamp {{ color: #64748b; font-size: 0.85rem; text-align: center; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🧬 Disease Risk Prediction Model</h1>
        <h1 style="font-size: 1.5rem; color: #6366f1;">Evaluation Report</h1>
        <p class="timestamp">Generated: {results['evaluation_timestamp']}</p>
        
        <div class="card">
            <h2>📊 Overall Metrics</h2>
            <div style="text-align: center;">
                <div class="metric">
                    <div class="metric-value">{metrics['accuracy']*100:.1f}%</div>
                    <div class="metric-label">Accuracy</div>
                </div>
                <div class="metric">
                    <div class="metric-value">{metrics['f1_score']['weighted']*100:.1f}%</div>
                    <div class="metric-label">F1 Score (Weighted)</div>
                </div>
                <div class="metric">
                    <div class="metric-value">{metrics['precision']['weighted']*100:.1f}%</div>
                    <div class="metric-label">Precision (Weighted)</div>
                </div>
                <div class="metric">
                    <div class="metric-value">{metrics['recall']['weighted']*100:.1f}%</div>
                    <div class="metric-label">Recall (Weighted)</div>
                </div>
            </div>
        </div>
        
        <div class="card">
            <h2>🎯 Precision, Recall, F1 Score</h2>
            <table>
                <tr>
                    <th>Metric</th>
                    <th>Macro</th>
                    <th>Micro</th>
                    <th>Weighted</th>
                </tr>
                <tr>
                    <td><strong>Precision</strong></td>
                    <td>{metrics['precision']['macro']:.4f}</td>
                    <td>{metrics['precision']['micro']:.4f}</td>
                    <td>{metrics['precision']['weighted']:.4f}</td>
                </tr>
                <tr>
                    <td><strong>Recall</strong></td>
                    <td>{metrics['recall']['macro']:.4f}</td>
                    <td>{metrics['recall']['micro']:.4f}</td>
                    <td>{metrics['recall']['weighted']:.4f}</td>
                </tr>
                <tr>
                    <td><strong>F1 Score</strong></td>
                    <td>{metrics['f1_score']['macro']:.4f}</td>
                    <td>{metrics['f1_score']['micro']:.4f}</td>
                    <td>{metrics['f1_score']['weighted']:.4f}</td>
                </tr>
            </table>
        </div>
        
        <div class="card">
            <h2>📈 AUC-ROC Scores</h2>
            <table>
                <tr>
                    <th>Class</th>
                    <th>AUC Score</th>
                </tr>
    """
    
    if 'per_class' in metrics.get('auc_roc', {}):
        for cls, auc in metrics['auc_roc']['per_class'].items():
            html += f"""
                <tr>
                    <td>{cls}</td>
                    <td>{auc:.4f}</td>
                </tr>
            """
    
    html += f"""
                <tr style="background: #f0f4ff;">
                    <td><strong>Macro Average</strong></td>
                    <td><strong>{metrics['auc_roc'].get('macro', 'N/A')}</strong></td>
                </tr>
                <tr style="background: #f0f4ff;">
                    <td><strong>Weighted Average</strong></td>
                    <td><strong>{metrics['auc_roc'].get('weighted', 'N/A')}</strong></td>
                </tr>
            </table>
        </div>
        
        <div class="card">
            <h2>📋 Per-Class Performance</h2>
            <table>
                <tr>
                    <th>Disease</th>
                    <th>Precision</th>
                    <th>Recall</th>
                    <th>F1 Score</th>
                    <th>Support</th>
                </tr>
    """
    
    for cls in results['class_names']:
        if cls in results['per_class_metrics']:
            m = results['per_class_metrics'][cls]
            html += f"""
                <tr>
                    <td>{cls}</td>
                    <td>{m['precision']:.4f}</td>
                    <td>{m['recall']:.4f}</td>
                    <td>{m['f1-score']:.4f}</td>
                    <td>{int(m['support'])}</td>
                </tr>
            """
    
    html += """
            </table>
        </div>
        
        <div class="card">
            <h2>ℹ️ Model Information</h2>
            <p><strong>Model Type:</strong> Ensemble (VotingClassifier)</p>
            <p><strong>Base Models:</strong> Logistic Regression, Random Forest, XGBoost</p>
            <p><strong>Number of Classes:</strong> """ + str(results['num_classes']) + """</p>
            <p><strong>Test Samples:</strong> """ + str(results['test_samples']) + """</p>
        </div>
        
    </div>
</body>
</html>
    """
    
    return html

def generate_text_report(results):
    """Generate a plain text report"""
    
    metrics = results["metrics"]
    
    txt = f"""
================================================================================
                    MODEL EVALUATION REPORT
                Disease Risk Prediction System
================================================================================
Generated: {results['evaluation_timestamp']}
Model Type: {results['model_type']}
Number of Classes: {results['num_classes']}
Test Samples: {results['test_samples']}

================================================================================
                    CLASSIFICATION METRICS
================================================================================

1. ACCURACY
--------------------------------------------------------------------------------
   Overall Accuracy: {metrics['accuracy']:.4f} ({metrics['accuracy']*100:.2f}%)

2. PRECISION
--------------------------------------------------------------------------------
   Macro:    {metrics['precision']['macro']:.4f}
   Micro:    {metrics['precision']['micro']:.4f}
   Weighted: {metrics['precision']['weighted']:.4f}

3. RECALL
--------------------------------------------------------------------------------
   Macro:    {metrics['recall']['macro']:.4f}
   Micro:    {metrics['recall']['micro']:.4f}
   Weighted: {metrics['recall']['weighted']:.4f}

4. F1 SCORE
--------------------------------------------------------------------------------
   Macro:    {metrics['f1_score']['macro']:.4f}
   Micro:    {metrics['f1_score']['micro']:.4f}
   Weighted: {metrics['f1_score']['weighted']:.4f}

5. AUC-ROC (Area Under the Curve - Receiver Operating Characteristic)
--------------------------------------------------------------------------------
   Macro Average:    {metrics['auc_roc'].get('macro', 'N/A')}
   Weighted Average: {metrics['auc_roc'].get('weighted', 'N/A')}
   
   Per-Class AUC Scores:
"""
    
    if 'per_class' in metrics.get('auc_roc', {}):
        for cls, auc in metrics['auc_roc']['per_class'].items():
            txt += f"      - {cls}: {auc:.4f}\n"
    
    txt += f"""
================================================================================
                    PER-CLASS PERFORMANCE
================================================================================

Disease                    | Precision | Recall  | F1 Score | Support
--------------------------------------------------------------------------------
"""
    
    for cls in results['class_names']:
        if cls in results['per_class_metrics']:
            m = results['per_class_metrics'][cls]
            txt += f"{cls:<26} | {m['precision']:.4f}    | {m['recall']:.4f}  | {m['f1-score']:.4f}   | {int(m['support'])}\n"
    
    txt += f"""
================================================================================
                    CONFUSION MATRIX
================================================================================

"""
    
    # Create confusion matrix as text
    classes = results['class_names']
    cm = results['confusion_matrix']
    
    # Header row
    txt += "Predicted ->  " + "  ".join([f"{c[:8]:>8}" for c in classes]) + "\n"
    txt += "Actual v\n"
    txt += "-" * 80 + "\n"
    
    for i, cls in enumerate(classes):
        row = "  ".join([f"{v:>8}" for v in cm[i]])
        txt += f"{cls[:12]:<12} | {row}\n"
    
    txt += f"""
================================================================================
                    REGRESSION METRICS (Template)
================================================================================
Note: These are template values for reference if regression is used.

R² Score (R-squared):  {results['regression_template']['r2_score']:.4f}
MSE (Mean Squared Error): {results['regression_template']['mse']:.4f}
RMSE (Root Mean Squared Error): {results['regression_template']['rmse']:.4f}
MAE (Mean Absolute Error): {results['regression_template']['mae']:.4f}

================================================================================
                           END OF REPORT
================================================================================
"""
    
    return txt

def main():
    print("="*60)
    print("MODEL EVALUATION SCRIPT")
    print("Disease Risk Prediction System")
    print("="*60)
    
    # Load artifacts
    model, preprocessor, label_encoder = load_artifacts()
    
    # Prepare test data
    X_test, y_test, test_df = prepare_data(preprocessor, label_encoder)
    
    # Run classification evaluation
    results = evaluate_classification(model, X_test, y_test, label_encoder)
    
    # Show regression metrics template (for reference)
    reg_metrics = evaluate_regression_metrics()
    results["regression_template"] = reg_metrics
    
    # Save results to JSON
    json_path = os.path.join(OUTPUT_DIR, 'evaluation_metrics.json')
    with open(json_path, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\n✅ JSON metrics saved to: {json_path}")
    
    # Generate and save text report
    txt_report = generate_text_report(results)
    txt_path = os.path.join(OUTPUT_DIR, 'evaluation_report.txt')
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(txt_report)
    print(f"✅ Text report saved to: {txt_path}")
    
    # Generate HTML report
    html_report = generate_html_report(results)
    html_path = os.path.join(OUTPUT_DIR, 'evaluation_report.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_report)
    print(f"✅ HTML report saved to: {html_path}")
    
    print("\n" + "="*60)
    print("EVALUATION COMPLETE!")
    print("="*60)
    
    # Also print text report to console
    print(txt_report)
    
    return results

if __name__ == "__main__":
    main()
