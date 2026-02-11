# End-to-End Disease Risk Prediction System

A "Dataset-First" machine learning system that predicts risk for 6 diseases using an Ensemble Model, served via FastAPI and Streamlit.

## Features
- **Dataset-Aware**: Automatically detects feature types and handles missing values.
- **Ensemble Model**: Combines XGBoost, Random Forest, and Logistic Regression.
- **Explainable AI**: SHAP explanations for every prediction.
- **Microservices**: FastAPI Backend + Streamlit Frontend.
- **No Docker**: Pure Python Virtual Environment deployment.

## Setup

1. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # OR venv\Scripts\activate on Windows
   ```

2. **Install Dependencies**
   ```bash
   pip install -r anti_gravity/requirements.txt
   ```

3. **Train Model**
   The model is trained on the provided dataset.
   ```bash
   python anti_gravity/src/train.py
   ```
   *Artifacts saved to `anti_gravity/models/`*

## Running the System

### Backend (FastAPI)
Starts the API on port 8000.
```bash
uvicorn anti_gravity.src.api.main:app --host 0.0.0.0 --port 8000
```
Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### Frontend (Streamlit)
Starts the UI on port 8501.
```bash
streamlit run anti_gravity/src/streamlit_app/app.py
```
URL: [http://localhost:8501](http://localhost:8501)

## Deployment (Linux/Systemd)
Service files and Nginx config are located in `anti_gravity/deployment/`.
1. Copy `.service` files to `/etc/systemd/system/`.
2. Copy `nginx.conf` to `/etc/nginx/sites-available/`.
3. Enable and start services.

## Architecture
- `src/preprocessing.py`: Dynamic pipeline.
- `src/train.py`: Training script.
- `src/api/`: Backend code.
- `src/streamlit_app/`: Frontend code.
