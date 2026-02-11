
import pandas as pd

df = pd.read_csv('dataset/train.csv')
cols = ['Blood cell count (mcL)', 'White Blood cell count (thousand per microliter)']
print(df[cols].agg(['min', 'max', 'mean', 'std']))
