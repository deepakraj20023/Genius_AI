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
DATASET_PATH = os.path.join(BASE_DIR, '..', 'dataset', 'train.csv')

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
        data = pd.DataFrame([request.features])
        X = preprocessor.transform(data)
        probs = model.predict_proba(X)[0]
        pred_idx = np.argmax(probs)
        pred_class = label_encoder.inverse_transform([pred_idx])[0]
        max_prob = float(probs[pred_idx])
        
        prob_dict = {
            label_encoder.inverse_transform([i])[0]: float(p) 
            for i, p in enumerate(probs)
        }
        
        explanation = []
        if explainer:
            shap_values = explainer.shap_values(X)
            shap_val_class = shap_values[pred_idx][0]
            f_names = feature_names if feature_names is not None else [f"Feature {i}" for i in range(len(shap_val_class))]
            feat_importance = list(zip(f_names, shap_val_class, X[0]))
            feat_importance.sort(key=lambda x: abs(x[1]), reverse=True)
            top_5 = feat_importance[:5]
            
            for name, shap_val, feature_val in top_5:
                direction = "increased" if shap_val > 0 else "decreased"
                explanation.append({
                    "feature": name,
                    "value": float(feature_val),
                    "impact": float(shap_val),
                    "text": f"Feature '{name}' {direction} risk for {pred_class} (Value: {feature_val:.2f}, Impact: {shap_val:.3f})"
                })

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
