import pandas as pd
import numpy as np
import joblib
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

class DatasetPreprocessor(BaseEstimator, TransformerMixin):
    def __init__(self, target_column='Disorder Subclass', id_column='Patient Id', drop_columns=None):
        self.target_column = target_column
        self.id_column = id_column
        self.drop_columns = drop_columns if drop_columns else []
        self.numeric_features = []
        self.categorical_features = []
        self.pipeline = None
        self.feature_names_out = None

    def fit(self, X, y=None):
        """
        Dynamically detects feature types and fits the preprocessing pipeline.
        X: pandas DataFrame
        """
        # Identification columns to drop
        cols_to_drop = [self.id_column, self.target_column] + self.drop_columns
        
        # NOTE: We keep 'Genetic Disorder' as a feature if available, as it provides 
        # valuable hierarchical context for predicting the Subclass.
        # if 'Genetic Disorder' in X.columns:
        #     cols_to_drop.append('Genetic Disorder')
            
        # Filter valid features
        valid_cols = [c for c in X.columns if c not in cols_to_drop]
        
        # Detect types
        self.numeric_features = [c for c in valid_cols if pd.api.types.is_numeric_dtype(X[c])]
        self.categorical_features = [c for c in valid_cols if c not in self.numeric_features]

        print(f"Detected {len(self.numeric_features)} numeric and {len(self.categorical_features)} categorical features.")

        # Build Transformers
        numeric_transformer = Pipeline(steps=[
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler', StandardScaler())
        ])

        categorical_transformer = Pipeline(steps=[
            ('imputer', SimpleImputer(strategy='most_frequent')),
            ('encoder', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
        ])

        # Column Transformer
        self.pipeline = ColumnTransformer(
            transformers=[
                ('num', numeric_transformer, self.numeric_features),
                ('cat', categorical_transformer, self.categorical_features)
            ],
            verbose_feature_names_out=False
        )

        self.pipeline.fit(X[valid_cols])
        
        # Capture feature names for SHAP later
        # Note: get_feature_names_out might require sklearn > 1.0
        try:
             self.feature_names_out = self.pipeline.get_feature_names_out()
        except AttributeError:
             # Fallback for older sklearn if needed, but assuming modern version
             pass
             
        return self

    def transform(self, X):
        """
        Applies transformations to X.
        Returns: Numpy array of processed features.
        """
        # Ensure we only pass the columns we identified
        valid_cols = self.numeric_features + self.categorical_features
        
        # Check if any detected columns are missing (robustness)
        missing_cols = set(valid_cols) - set(X.columns)
        if missing_cols:
            print(f"Warning: Missing columns in input: {missing_cols}. Filling with NaN.")
            for c in missing_cols:
                X[c] = np.nan
        
        return self.pipeline.transform(X[valid_cols])

    def get_feature_names(self):
        return self.feature_names_out if self.feature_names_out is not None else []

def save_preprocessor(preprocessor, path='models/preprocessor.pkl'):
    joblib.dump(preprocessor, path)
    print(f"Preprocessor saved to {path}")

def load_preprocessor(path='models/preprocessor.pkl'):
    return joblib.load(path)
