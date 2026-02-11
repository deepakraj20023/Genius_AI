
import requests
import json
import pandas as pd

API_URL = "http://localhost:8001/batch_predict"
FILE_PATH = "anti_gravity/data/batch_samples/batch_general_sample.csv"

def test():
    print(f"Testing {API_URL}...")
    with open(FILE_PATH, "rb") as f:
        files = {'file': f}
        response = requests.post(API_URL, files=files)
        
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Received {len(data)} records")
        # Check for any value that might be problematic
        df = pd.DataFrame(data)
        print("Columns:", df.columns.tolist())
        print("Missing values in results:", df.isnull().sum().sum())
    else:
        print("Error:", response.text)

if __name__ == "__main__":
    test()
