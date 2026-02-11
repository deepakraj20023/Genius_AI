"""
Script to generate sample batch prediction files for testing.
Creates 3 distinct CSV files simulating different patient groups.
"""

import pandas as pd
import numpy as np
import os

# Paths - Fixed for Windows/Project Structure
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) # src
ANTI_GRAVITY_DIR = os.path.dirname(BASE_DIR)          # anti_gravity
PROJECT_DIR = os.path.dirname(ANTI_GRAVITY_DIR)       # projectgeneius
# Dataset is in projectgeneius/dataset/train.csv
DATASET_PATH = os.path.join(PROJECT_DIR, 'dataset', 'train.csv')
# Output to anti_gravity/data/batch_samples
OUTPUT_DIR = os.path.join(ANTI_GRAVITY_DIR, 'data', 'batch_samples')

os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_samples():
    print(f"Loading base data from {DATASET_PATH}...")
    try:
        df = pd.read_csv(DATASET_PATH)
    except FileNotFoundError:
        print("Error: train.csv not found. Please ensure dataset is present.")
        return

    # Columns to keep for input (removing targets and noise)
    cols_to_keep = [c for c in df.columns if c not in [
        'Disorder Subclass', 'Genetic Disorder', 
        'Patient First Name', 'Family Name', 'Father\'s name', 
        'Institute Name', 'Location of Institute'
    ]]
    
    # We want to keep 'Genetic Disorder' if we are treating it as a feature now
    # But for pure 'input' simulation, we might pretend we don't know it, 
    # OR if our model uses it (as per recent improvement), we should keep it.
    # The recent change allowed 'Genetic Disorder' as a FEATURE.
    # So we should actually INCLUDE it in the input files if the user is expected to provide it,
    # or simulate it being unknown if the user can't provide it.
    # Given the previous context, let's include it but maybe rename or clarify.
    # Actually, for the API input, we need exactly the columns the model expects.
    # Let's keep 'Genetic Disorder' as the model now uses it.
    
    input_cols = [c for c in df.columns if c not in [
        'Disorder Subclass', # Target
        'Patient First Name', 'Family Name', 'Father\'s name', 
        'Institute Name', 'Location of Institute',
        'Patient Id' # Usually not needed for prediction but good for tracking
    ]]
    
    # 1. General Random Sample (Mixed cases)
    print("Generating 'batch_general_sample.csv'...")
    df_general = df[input_cols].sample(n=20, random_state=42)
    # Add fake IDs for realism
    df_general.insert(0, 'Patient Id', [f"PT-GEN-{i:04d}" for i in range(20)])
    df_general.to_csv(os.path.join(OUTPUT_DIR, 'batch_general_sample.csv'), index=False)
    
    # 2. Pediatric Cases (Age < 10)
    print("Generating 'batch_pediatric_cases.csv'...")
    # Filter for young patients (assuming 'Patient Age' exists)
    if 'Patient Age' in df.columns:
        df_pediatric = df[df['Patient Age'] < 10][input_cols].sample(n=15, random_state=42)
        df_pediatric.insert(0, 'Patient Id', [f"PT-PED-{i:04d}" for i in range(15)])
        df_pediatric.to_csv(os.path.join(OUTPUT_DIR, 'batch_pediatric_cases.csv'), index=False)
    
    # 3. High Risk / Critical Care (Abnormal Blood Tests)
    print("Generating 'batch_critical_care.csv'...")
    # Filter for 'Abnormal' blood tests if column exists
    if 'Blood test result' in df.columns:
        # Check values
        abnormal_mask = df['Blood test result'].astype(str).str.contains('Abnormal', case=False, na=False)
        if abnormal_mask.sum() > 0:
            df_critical = df[abnormal_mask][input_cols].sample(n=15, random_state=99)
            df_critical.insert(0, 'Patient Id', [f"PT-CRIT-{i:04d}" for i in range(15)])
            df_critical.to_csv(os.path.join(OUTPUT_DIR, 'batch_critical_care.csv'), index=False)
            
    print(f"\n✅ Created 3 batch files in: {OUTPUT_DIR}")

if __name__ == "__main__":
    generate_samples()
