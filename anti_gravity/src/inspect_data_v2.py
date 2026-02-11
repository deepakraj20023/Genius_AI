import pandas as pd
import sys

# Set encoding to utf-8 just in case
sys.stdout.reconfigure(encoding='utf-8')

try:
    df = pd.read_csv(r"C:\Users\dell\projectgeneius\dataset\train.csv")
    
    with open("dataset_info.txt", "w", encoding="utf-8") as f:
        f.write("COLUMNS:\n")
        for col in df.columns:
            f.write(f"- {col}\n")
        
        f.write("\nSHAPE: " + str(df.shape) + "\n")
        
        f.write("\nGENETIC DISORDER COUNTS:\n")
        if 'Genetic Disorder' in df.columns:
            f.write(df['Genetic Disorder'].value_counts().to_string())
        else:
            f.write("Genetic Disorder column not found")
            
        f.write("\n\nDISORDER SUBCLASS COUNTS:\n")
        if 'Disorder Subclass' in df.columns:
            f.write(df['Disorder Subclass'].value_counts().to_string())
        else:
            f.write("Disorder Subclass column not found")
            
    print("Info saved to dataset_info.txt")

except Exception as e:
    print(f"Error: {e}")
