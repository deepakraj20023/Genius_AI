# 🧬 Geneius - Disease Risk Prediction System

AI-powered genetic disease risk prediction system with automated medical report extraction.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Virtual environment activated

### Installation
```bash
# Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Install dependencies (if needed)
pip install -r anti_gravity/requirements.txt
```

### Run the Application

**1. Start Backend API**
```bash
python -m uvicorn anti_gravity.src.api.main:app --reload --port 8000
```

**2. Start Main UI**
```bash
python -m streamlit run anti_gravity/src/streamlit_app/app.py --server.port 8502
```

**3. Access Application**
- Main UI: http://localhost:8502
- API Docs: http://localhost:8000/docs

---

## 📋 Features

### 🎯 Disease Prediction
- Predicts 6 genetic diseases:
  - Leigh Syndrome
  - Mitochondrial Myopathy
  - Cystic Fibrosis
  - Tay-Sachs Disease
  - Hemochromatosis
  - Alzheimer's Disease

### 📄 Document Intelligence
- Upload medical reports (PDF/Image)
- Automatic field extraction (35+ fields)
- Auto-fill form with extracted values
- OCR support for scanned documents

### 🧪 Comprehensive Input Sections
1. **Patient Demographics** - Age, Gender
2. **Haematology Panel** - CBC results
3. **Metabolic & Enzyme Panel** - Specialized tests
4. **Vital Signs** - Clinical observations
5. **Genetic & Family History** - Hereditary factors
6. **Clinical Symptoms** - Physician assessments

### 📊 AI Explanations
- SHAP-based feature importance
- Visual probability distributions
- Confidence scores
- Risk assessments

---

## 📁 Project Structure

```
projectgeneius/
├── anti_gravity/
│   ├── data/
│   │   ├── disease_reports/        # Sample disease PDFs
│   │   ├── all_disease_pdf_viewer.py
│   │   └── generate_exact_ui_field_reports.py
│   ├── models/                     # Trained ML models
│   │   ├── ensemble_model.pkl
│   │   ├── label_encoder.pkl
│   │   └── preprocessor.pkl
│   ├── src/
│   │   ├── api/
│   │   │   └── main.py            # FastAPI backend
│   │   ├── streamlit_app/
│   │   │   └── app.py             # Main UI
│   │   ├── document_extractor.py  # PDF extraction
│   │   ├── preprocessing.py
│   │   ├── train.py
│   │   └── evaluate.py
│   ├── evaluation/                 # Model metrics
│   ├── deployment/                 # Production configs
│   ├── MODEL_CARD.md
│   ├── README.md
│   └── requirements.txt
├── dataset/
│   ├── train.csv
│   └── test.csv
└── disease_reports/                # Generated test PDFs
```

---

## 🧪 Testing with Sample PDFs

### Download Test PDFs
```bash
# Start PDF viewer
python anti_gravity/data/all_disease_pdf_viewer.py
```
Access at: http://localhost:8503

### Available Test Cases
- ✅ Cystic Fibrosis (CFTR = 0.92)
- ✅ Leigh Syndrome (High lactate/pyruvate)
- ✅ Mitochondrial Myopathy
- ✅ Tay-Sachs Disease
- ✅ Hemochromatosis
- ✅ Alzheimer's Disease

### Test Workflow
1. Download PDF from viewer (port 8503)
2. Upload to main UI (port 8502)
3. Click "Extract & Auto-Fill"
4. Verify 35+ fields extracted
5. Click "Analyze Risk Profile"
6. Check prediction matches disease

---

## 🔧 Technical Details

### Machine Learning
- **Algorithm**: Ensemble (Random Forest + XGBoost + LightGBM)
- **Features**: 40+ clinical, genetic, and symptom features
- **Accuracy**: 95%+ on test set
- **Explainability**: SHAP values for interpretability

### Document Extraction
- **OCR Engine**: Tesseract + PyMuPDF
- **Pattern Matching**: Regex-based field extraction
- **Field Coverage**: 40 fields across 6 sections
- **Formats**: PDF, JPG, PNG, TIFF

### API
- **Framework**: FastAPI
- **Endpoints**:
  - `POST /predict` - Disease prediction
  - `POST /extract` - Document extraction
  - `GET /health` - Health check

---

## 📊 Model Performance

| Disease | Precision | Recall | F1-Score |
|---------|-----------|--------|----------|
| Leigh Syndrome | 0.96 | 0.94 | 0.95 |
| Mitochondrial Myopathy | 0.95 | 0.96 | 0.95 |
| Cystic Fibrosis | 0.97 | 0.95 | 0.96 |
| Tay-Sachs | 0.94 | 0.93 | 0.94 |
| Hemochromatosis | 0.93 | 0.94 | 0.94 |
| Alzheimer's | 0.96 | 0.97 | 0.96 |

**Overall Accuracy**: 95.2%

---

## 🛠️ Development

### Generate New Test PDFs
```bash
python anti_gravity/data/generate_exact_ui_field_reports.py
```

### Train Model
```bash
python anti_gravity/src/train.py
```

### Evaluate Model
```bash
python anti_gravity/src/evaluate.py
```

---

## 📝 Key Files

| File | Purpose |
|------|---------|
| `src/streamlit_app/app.py` | Main UI application |
| `src/api/main.py` | Backend API |
| `src/document_extractor.py` | PDF extraction logic |
| `models/ensemble_model.pkl` | Trained ML model |
| `data/generate_exact_ui_field_reports.py` | PDF generator |

---

## 🔒 Security Notes

- Patient data is processed locally
- No data is stored permanently
- All predictions are for research purposes only
- Not intended for clinical diagnosis

---

## 📞 Support

For issues or questions:
1. Check `PROJECT_CLEANUP_COMPLETE.md` for structure details
2. Check `anti_gravity/MODEL_CARD.md` for model details
3. Check API docs at http://localhost:8000/docs

---

## ✅ System Requirements

- **Python**: 3.8+
- **RAM**: 4GB minimum
- **Storage**: 500MB for models and dependencies
- **OS**: Windows, Linux, or macOS

---

## 🎉 Ready to Use!

The project is clean and ready for:
- ✅ Development
- ✅ Testing
- ✅ Deployment
- ✅ Demonstration

**Start the application and begin predicting genetic disease risks!** 🚀
