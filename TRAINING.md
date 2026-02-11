# Dataset Documentation

## Overview
This dataset contains patient health records including genetic, clinical, and demographic features. Use this to predict disease risk.

**Source**: `dataset/train.csv`
**Total Rows**: 22,083
**Total Columns**: 45

## Target Label
**Primary Target**: `Disorder Subclass`
**Target Type**: Multi-class Classification (Subset of 6 specific diseases)

### Selected Disease Targets
1. **Leigh syndrome**
2. **Mitochondrial myopathy**
3. **Cystic fibrosis**
4. **Tay-Sachs**
5. **Hemochromatosis**
6. **Alzheimer's**

## Features
The system automatically detects feature types. All columns except `Patient Id` and targets (`Disorder Subclass`, `Genetic Disorder`) are treated as features.

### Feature Types
- **Numeric**: Age, Clinical measurements, etc. -> *Strategy: Median Imputation + StandardScaler*
- **Categorical**: Gender, Inherited genes (Yes/No), Status, etc. -> *Strategy: Mode Imputation + OneHotEncoding*

## Preprocessing Rules
- **Missing Values**: Handled via imputation (Median for numeric, Mode for categorical).
- **Encoding**: OneHotEncoding for categories.
- **Scaling**: Standard Scaling for all numeric features.
- **Input**: Raw dataframe.
- **Output**: Processed feature matrix ready for XGBoost/Model training.
