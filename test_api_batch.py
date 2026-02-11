
import requests
import os

API_URL = "http://localhost:8001/batch_predict"
FILE_PATH = "anti_gravity/data/batch_samples/batch_general_sample.csv"

def test():
    if not os.path.exists(FILE_PATH):
        print(f"Error: {FILE_PATH} not found")
        return

    print(f"Sending request to {API_URL}...")
    with open(FILE_PATH, "rb") as f:
        try:
            files = {'file': ('test.csv', f, 'text/csv')}
            response = requests.post(API_URL, files=files, timeout=60)
            print(f"Status Code: {response.status_code}")
            if response.status_code == 200:
                print(f"Success! Received {len(response.json())} records.")
                # Print first record to check for NaNs
                print("First record sample:", response.json()[0])
            else:
                print("Error Response Body:")
                print(response.text)
        except Exception as e:
            print(f"Connection Error: {e}")

if __name__ == "__main__":
    test()
