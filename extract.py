import os
import json
import requests
import config

def create_directories():
    for directory in [config.JSON_DIR, config.CSV_DIR, config.XML_DIR, config.PARQUET_DIR]:
        os.makedirs(directory, exist_ok=True)

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def save_json(data, filename):
    filepath = os.path.join(config.JSON_DIR, filename)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Saved {len(data)} records to {filepath}")
    return filepath

def extract():
    print("Starting Extraction Phase...")
    create_directories()
    
    for entity, url in config.API_ENDPOINTS.items():
        print(f"Fetching {entity} from {url}...")
        try:
            data = fetch_data(url)
            save_json(data, f"{entity}.json")
        except Exception as e:
            print(f"Error fetching {entity}: {e}")

if __name__ == "__main__":
    extract()
