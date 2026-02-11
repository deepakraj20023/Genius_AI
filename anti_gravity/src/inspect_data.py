import pandas as pd
import os

try:
    df = pd.read_csv(r"C:\Users\dell\projectgeneius\dataset\train.csv")
    print("Columns:", df.columns.tolist())
    print("\nShape:", df.shape)
    print("\nMissing values:\n", df.isnull().sum())
    
    # Check potential targets (likely the last columns based on previous peek)
    # Assuming 'Disorder Subclass' and 'Genetic Disorder' are the targets based on the glimpse
    if 'Genetic Disorder' in df.columns:
        print("\nGeneric Disorder Distribution:\n", df['Genetic Disorder'].value_counts())
    
    if 'Disorder Subclass' in df.columns:
        print("\nDisorder Subclass Distribution:\n", df['Disorder Subclass'].value_counts())
        
except Exception as e:
    print(e)
