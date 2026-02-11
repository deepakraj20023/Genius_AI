import pandas as pd
import sys

# Force UTF-8 encoding for stdout
sys.stdout.reconfigure(encoding='utf-8')

try:
    df = pd.read_csv(r"C:\Users\dell\projectgeneius\dataset\train.csv")
    
    print("\n--- DISORDER SUBCLASS COUNTS ---")
    if 'Disorder Subclass' in df.columns:
        counts = df['Disorder Subclass'].value_counts()
        for disease, count in counts.items():
            print(f"{disease}: {count}")
    else:
        print("Disorder Subclass column missing")

    print("\n--- COLUMNS ---")
    print(df.columns.tolist())

except Exception as e:
    print(e)
