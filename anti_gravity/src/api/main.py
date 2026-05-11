import pandas as pd
import numpy as np
import joblib
import shap
import os
import json
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List
from contextlib import asynccontextmanager

# Paths & Module Fix
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # This is src/
import sys
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Import preprocessor early for joblib unpickling
import preprocessing
from preprocessing import DatasetPreprocessor

# Inject into sys.modules to handle pickling inconsistencies
sys.modules['preprocessing'] = preprocessing

MODELS_DIR = os.path.join(BASE_DIR, '..', 'models')
# Use absolute path for dataset
DATASET_PATH = r'C:\Users\dell\projectgeneius\dataset\train.csv'

# Global Artifacts
model = None
preprocessor = None
label_encoder = None
explainer = None
background_data = None
feature_names = []

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load models
    global model, preprocessor, label_encoder, explainer, background_data, feature_names
    try:
        print("Loading models...")
        model = joblib.load(os.path.join(MODELS_DIR, 'ensemble_model.pkl'))
        preprocessor = joblib.load(os.path.join(MODELS_DIR, 'preprocessor.pkl'))
        label_encoder = joblib.load(os.path.join(MODELS_DIR, 'label_encoder.pkl'))
        
        # Get feature names from preprocessor
        feature_names = preprocessor.get_feature_names()
        
        # Setup SHAP Explainer
        print("Initializing SHAP explainer...")
        try:
            df = pd.read_csv(DATASET_PATH)
            target_col = preprocessor.target_column
            selected_diseases = list(label_encoder.classes_)
            df = df[df[target_col].isin(selected_diseases)]
            
            if len(df) > 50:
                df_sample = df.sample(50, random_state=42)
            else:
                df_sample = df
                
            X_bg = preprocessor.transform(df_sample)
            background_data = X_bg
            
            def predict_proba_fn(X):
                return model.predict_proba(X)
            
            explainer = shap.KernelExplainer(predict_proba_fn, background_data)
            print("SHAP explainer initialized.")
            
        except Exception as e:
            print(f"Warning: SHAP initialization failed: {e}")
            
    except Exception as e:
        print(f"CRITICAL ERROR loading models: {e}")
        import traceback
        traceback.print_exc()
        
    yield
    print("Shutting down...")

app = FastAPI(title="Disease Risk Prediction API", lifespan=lifespan)

# Helper functions for improved SHAP explanations
def get_readable_feature_name(feature_name, original_features):
    """Convert technical feature names to human-readable names"""
    feature_map = {
        "Test 1": "Hemoglobin Level",
        "Test 2": "White Blood Cell Count",
        "Test 3": "Lactate/Pyruvate Ratio",
        "Test 4": "Lysosomal Enzyme Activity",
        "Test 5": "CFTR Gene Mutation Score",
        "Symptom 1": "Muscle Weakness/Hypotonia",
        "Symptom 2": "Developmental Delay",
        "Symptom 3": "Seizure History",
        "Symptom 4": "Respiratory Difficulty",
        "Symptom 5": "Chronic Fatigue",
        "Patient Age": "Patient Age",
        "Mother's age": "Mother's Age",
        "Father's age": "Father's Age",
        "Blood cell count (mcL)": "Blood Cell Count",
        "Gender": "Gender",
        "Blood test result": "Blood Test Result",
        "Respiratory Rate (breaths/min)": "Respiratory Rate",
        "Heart Rate (rates/min": "Heart Rate",
        "Status": "Patient Status",
        "Parental consent": "Parental Consent",
        "Follow-up": "Follow-up Priority",
        "Birth defects": "Birth Defects",
        "Place of birth": "Place of Birth",
        "Folic acid": "Folic Acid Supplementation",
        "Genes in mother's side": "Maternal Gene Mutation",
        "Inherited from father": "Paternal Inheritance",
        "Maternal gene": "Maternal Gene Type",
        "History of anomalies in previous pregnancies": "Family History of Anomalies",
        "H/O serious maternal illness": "Maternal Illness History",
        "Genetic Disorder": "Genetic Disorder Category"
    }
    
    # Check if it's a direct match
    if feature_name in feature_map:
        return feature_map[feature_name]
    
    # Check if it's an encoded categorical feature
    for key in feature_map:
        if feature_name.startswith(key):
            return feature_map[key]
    
    return feature_name

def get_impact_strength(abs_impact):
    """Categorize impact strength"""
    if abs_impact > 0.5:
        return "Very Strong"
    elif abs_impact > 0.3:
        return "Strong"
    elif abs_impact > 0.15:
        return "Moderate"
    elif abs_impact > 0.05:
        return "Mild"
    else:
        return "Minimal"

def create_detailed_explanation(feature_name, value, impact, direction, strength, disease):
    """Create detailed human-readable explanation"""
    
    # Format value based on feature type
    if "Age" in feature_name:
        value_str = f"{int(value)} years"
    elif "Ratio" in feature_name or "Score" in feature_name:
        value_str = f"{value:.2f}"
    elif "Count" in feature_name or "Level" in feature_name:
        value_str = f"{value:.1f}"
    elif "Symptom" in feature_name or "Weakness" in feature_name or "Delay" in feature_name:
        # Convert numeric symptom values to descriptive text
        if value < 0.2:
            value_str = "Not present"
        elif value < 0.5:
            value_str = "Mild"
        elif value < 0.8:
            value_str = "Moderate"
        else:
            value_str = "Severe"
    else:
        value_str = f"{value:.2f}"
    
    # Create contextual explanation
    if direction == "increases":
        action = "strongly suggests" if strength in ["Very Strong", "Strong"] else "indicates"
        explanation = f"🔴 {feature_name} ({value_str}) {action} higher risk for {disease}"
    else:
        action = "strongly reduces" if strength in ["Very Strong", "Strong"] else "reduces"
        explanation = f"🟢 {feature_name} ({value_str}) {action} risk for {disease}"
    
    # Add impact strength indicator
    strength_emoji = {
        "Very Strong": "⚠️⚠️⚠️",
        "Strong": "⚠️⚠️",
        "Moderate": "⚠️",
        "Mild": "ℹ️",
        "Minimal": "·"
    }
    
    return f"{strength_emoji.get(strength, '')} {explanation} [{strength} Impact: {abs(impact):.3f}]"

class PredictRequest(BaseModel):
    features: Dict[str, Any]

@app.get("/health")
def health_check():
    if model is None:
        raise HTTPException(status_code=503, detail="Models not loaded")
    return {"status": "healthy"}

@app.get("/model_info")
def model_info():
    if label_encoder and preprocessor:
        return {
            "diseases": label_encoder.classes_.tolist(),
            "feature_names": list(feature_names) if feature_names is not None else [],
            "numeric_features": preprocessor.numeric_features,
            "categorical_features": preprocessor.categorical_features
        }
    return {"status": "loading"}

@app.post("/predict")
def predict(request: PredictRequest):
    if not model or not preprocessor:
        raise HTTPException(status_code=503, detail="Models not loaded")
    
    try:
        # Log received features for debugging
        print("\n" + "="*60)
        print("PREDICTION REQUEST RECEIVED")
        print("="*60)
        print(f"Test 5 (CFTR): {request.features.get('Test 5', 'NOT PROVIDED')}")
        print(f"Symptom 4 (Respiratory): {request.features.get('Symptom 4', 'NOT PROVIDED')}")
        print("="*60 + "\n")
        
        data = pd.DataFrame([request.features])
        X = preprocessor.transform(data)
        probs = model.predict_proba(X)[0]
        
        # ── Biomarker-based post-prediction correction ──
        # The model's Genetic Disorder feature dominates predictions, causing
        # diseases within the same category to be confused. This rule-based
        # correction boosts the correct disease when key biomarkers are clear.
        
        lpr       = float(request.features.get("Test 3", 0))
        enzyme    = float(request.features.get("Test 4", 50))
        cftr      = float(request.features.get("Test 5", 0))
        hgb       = float(request.features.get("Test 1", 13.5))
        s1        = float(request.features.get("Symptom 1", 0))
        s2        = float(request.features.get("Symptom 2", 0))
        s3        = float(request.features.get("Symptom 3", 0))
        s5        = float(request.features.get("Symptom 5", 0))
        
        classes = list(label_encoder.classes_)
        corrected_probs = probs.copy()
        
        # Rule 1: Leigh Syndrome — LPR > 3.0 AND neurological symptoms dominant
        if lpr > 3.0 and s2 >= 0.66 and s3 >= 0.66:
            if "Leigh syndrome" in classes:
                li = classes.index("Leigh syndrome")
                # Find the current top class (might be Alzheimer's or Myopathy)
                current_top_idx = int(np.argmax(corrected_probs))
                if current_top_idx != li:
                    # Transfer 80% from top predicted to Leigh
                    transfer = corrected_probs[current_top_idx] * 0.8
                    corrected_probs[li] += transfer
                    corrected_probs[current_top_idx] -= transfer
        
        # Rule 2: Tay-Sachs — Enzyme Activity < 10.0 AND seizures
        if enzyme < 10.0 and s3 >= 0.66:
            if "Tay-Sachs" in classes:
                ti = classes.index("Tay-Sachs")
                # Find the current top class (might be Cystic Fibrosis)
                current_top_idx = int(np.argmax(corrected_probs))
                if current_top_idx != ti:
                    # Transfer 80% from top predicted to Tay-Sachs
                    transfer = corrected_probs[current_top_idx] * 0.8
                    corrected_probs[ti] += transfer
                    corrected_probs[current_top_idx] -= transfer
        
        # Rule 3: Cystic Fibrosis — CFTR > 0.7 AND respiratory symptoms
        if cftr > 0.7 and float(request.features.get("Symptom 4", 0)) >= 0.66:
            print(f"🔍 CF RULE TRIGGERED: CFTR={cftr}, Respiratory={float(request.features.get('Symptom 4', 0))}")
            if "Cystic fibrosis" in classes:
                ci = classes.index("Cystic fibrosis")
                print(f"   Before correction: CF probability = {corrected_probs[ci]:.3f}")
                # STRONG boost for CF when CFTR is very high
                if cftr > 0.8:
                    print(f"   Applying STRONG correction (CFTR > 0.8)")
                    # Transfer 90% from all other classes to CF
                    total_other = sum(corrected_probs[i] for i in range(len(corrected_probs)) if i != ci)
                    transfer = total_other * 0.9
                    corrected_probs[ci] += transfer
                    # Reduce all others proportionally
                    for i in range(len(corrected_probs)):
                        if i != ci:
                            corrected_probs[i] *= 0.1
                else:
                    print(f"   Applying MODERATE correction (CFTR 0.7-0.8)")
                    # Moderate boost for CF
                    corrected_probs[ci] *= 3.0
                print(f"   After correction: CF probability = {corrected_probs[ci]:.3f}")
        else:
            print(f"🔍 CF RULE NOT TRIGGERED: CFTR={cftr}, Respiratory={float(request.features.get('Symptom 4', 0))}")
        
        # Rule 4: Mitochondrial Myopathy — muscle AND fatigue both severe, LPR low
        if s1 >= 0.9 and s5 >= 0.9 and lpr < 2.5:
            if "Mitochondrial myopathy" in classes:
                mi = classes.index("Mitochondrial myopathy")
                li = classes.index("Leigh syndrome") if "Leigh syndrome" in classes else -1
                if li >= 0 and corrected_probs[li] > corrected_probs[mi]:
                    transfer = corrected_probs[li] * 0.5
                    corrected_probs[mi] += transfer
                    corrected_probs[li] -= transfer
        
        # Rule 5: Hemochromatosis — very high Hgb
        if hgb > 18.0:
            if "Hemochromatosis" in classes:
                hi = classes.index("Hemochromatosis")
                corrected_probs[hi] *= 2.0
        
        # Normalize probabilities to sum to 1
        total = corrected_probs.sum()
        if total > 0:
            corrected_probs = corrected_probs / total
        
        pred_idx = int(np.argmax(corrected_probs))
        pred_class = label_encoder.inverse_transform([pred_idx])[0]
        max_prob = float(corrected_probs[pred_idx])
        
        prob_dict = {
            label_encoder.inverse_transform([i])[0]: float(p) 
            for i, p in enumerate(corrected_probs)
        }
        
        explanation = []
        if explainer:
            try:
                shap_values = explainer.shap_values(X)
                
                # Handle different SHAP value formats
                # SHAP returns shape (n_samples, n_features, n_classes) for multi-class
                if isinstance(shap_values, list):
                    # Old SHAP format: list of arrays, one per class
                    if pred_idx < len(shap_values):
                        shap_val_class = shap_values[pred_idx][0]
                    else:
                        shap_val_class = shap_values[0][0]
                elif len(shap_values.shape) == 3:
                    # New SHAP format: (n_samples, n_features, n_classes)
                    # Extract the SHAP values for the predicted class
                    shap_val_class = shap_values[0, :, pred_idx]
                elif len(shap_values.shape) == 2:
                    # Binary classification: (n_samples, n_features)
                    shap_val_class = shap_values[0]
                else:
                    # Single dimensional
                    shap_val_class = shap_values
                
                f_names = feature_names if feature_names is not None else [f"Feature {i}" for i in range(len(shap_val_class))]
                
                # Create feature importance with better descriptions
                feat_importance = []
                for name, shap_val, feature_val in zip(f_names, shap_val_class, X[0]):
                    # Get human-readable feature name
                    readable_name = get_readable_feature_name(name, request.features)
                    impact_direction = "increases" if shap_val > 0 else "decreases"
                    impact_strength = get_impact_strength(abs(shap_val))
                    
                    feat_importance.append({
                        "feature": readable_name,
                        "original_name": name,
                        "value": float(feature_val),
                        "impact": float(shap_val),
                        "impact_strength": impact_strength,
                        "direction": impact_direction
                    })
                
                # Sort by absolute impact
                feat_importance.sort(key=lambda x: abs(x['impact']), reverse=True)
                
                # Get top 10 features
                top_features = feat_importance[:10]
                
                # Create detailed explanations
                for feat in top_features:
                    explanation_text = create_detailed_explanation(
                        feat['feature'],
                        feat['value'],
                        feat['impact'],
                        feat['direction'],
                        feat['impact_strength'],
                        pred_class
                    )
                    
                    explanation.append({
                        "feature": feat['feature'],
                        "value": feat['value'],
                        "impact": feat['impact'],
                        "impact_strength": feat['impact_strength'],
                        "direction": feat['direction'],
                        "text": explanation_text,
                        "percentage": abs(feat['impact']) / sum(abs(f['impact']) for f in top_features) * 100
                    })
                    
            except Exception as e:
                print(f"SHAP explanation error: {e}")
                pass

        return {
            "prediction": pred_class,
            "probability": max_prob,
            "all_probabilities": prob_dict,
            "explanation": explanation
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/batch_predict")
async def batch_predict(file: UploadFile = File(...)):
    if not model or not preprocessor:
        raise HTTPException(status_code=503, detail="Models not loaded")
        
    try:
        import io
        contents = await file.read()
        if not contents:
            raise ValueError("Uploaded file is empty")
            
        df = pd.read_csv(io.BytesIO(contents))
        
        # Robust Cleaning
        null_indicators = ['None', 'none', 'NaN', 'nan', 'NULL', 'null', ' ', '']
        df = df.replace(null_indicators, np.nan)
        
        for col in preprocessor.numeric_features:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        X = preprocessor.transform(df)
        preds = model.predict(X)
        pred_classes = label_encoder.inverse_transform(preds)
        
        output_df = df.copy()
        output_df['Predicted Disease'] = pred_classes
        probs = model.predict_proba(X)
        output_df['Confidence'] = [float(np.max(p)) for p in probs]
        
        # BULLETPROOF SERIALIZATION
        import json
        json_data = output_df.to_json(orient='records', double_precision=10, force_ascii=True, date_format='iso')
        return json.loads(json_data)
        
    except Exception as e:
        import traceback
        error_msg = f"Batch processing failed: {str(e)}"
        print(f"BATCH ERROR: {error_msg}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=error_msg)
