# Model Card: Disease Risk Predictor

## Model Details
- **Type**: Ensemble Classifier (Soft Voting)
- **Components**: XGBoost, Random Forest, Logistic Regression
- **Input**: Patient genetic, clinical, and demographic features (Auto-detected)
- **Output**: Risk probability for 6 specific diseases.

## Intended Use
- **Purpose**: Academic research and decision support demonstration.
- **Target Audience**: Researchers, Students.
- **Not Suited For**: Clinical diagnosis or treatment decisions.

## Data
- **Source**: Private dataset (`dataset/train.csv`).
- **Features**: 40+ features including Age, Gender, Genetic Markers, etc.
- **Preprocessing**: Median imputation (numeric), Mode imputation (categorical), OneHotEncoding, StandardScaler.

## 📊 Model Performance
**Current Version:** 2.0 (Enhanced Ensemble)

| Metric | Score | Notes |
|--------|-------|-------|
| **Accuracy** | **64.4%** | Significant improvement from 45% baseline |
| **AUC-ROC** | **91.3%** | Excellent discrimination capability |
| **F1 Score** | **0.640** | Weighted average |

### Per-Class Performance
| Disease | Precision | Recall | F1-Score |
|---------|-----------|--------|----------|
| **Alzheimer's** | 1.00 | 0.93 | 0.97 |
| **Cystic Fibrosis** | 0.95 | 0.82 | 0.88 |
| **Hemochromatosis** | 0.45 | 0.25 | 0.32 |
| **Leigh Syndrome** | 0.59 | 0.71 | 0.64 |
| **Mitochondrial Myopathy** | 0.54 | 0.50 | 0.52 |
| **Tay-Sachs** | 0.63 | 0.70 | 0.66 |

### Confusion Areas
- **Leigh Syndrome** vs **Mitochondrial Myopathy**: These conditions share many physiological markers, leading to some model confusion.
- **Hemochromatosis**: Lower performance due to limited distinctive features in the anonymous "Test" fields.

## Performance
- See `evaluation_report.html` for detailed metrics per disease.
- Optimized for Macro-F1 score to handle class imbalance.

## Ethical Considerations
- **Bias**: The model learns from provided data which may have demographic biases.
- **Privacy**: No PII is stored. Inputs are processed ephemerally.
