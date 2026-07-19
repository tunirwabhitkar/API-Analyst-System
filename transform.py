import os
import json
import pandas as pd
import xml.etree.ElementTree as ET
import config

def load_json(filepath):
    with open(filepath, 'r') as f:
        return json.load(f)

def flatten_products(data):
    flattened = []
    for item in data:
        flat_item = item.copy()
        if 'category' in flat_item and isinstance(flat_item['category'], dict):
            flat_item['category_id'] = flat_item['category'].get('id')
            flat_item['category_name'] = flat_item['category'].get('name')
            del flat_item['category']
        
        if 'images' in flat_item and isinstance(flat_item['images'], list):
            flat_item['images'] = ",".join(flat_item['images'])
            
        flattened.append(flat_item)
    return flattened

def json_to_xml(data, root_name, item_name):
    root = ET.Element(root_name)
    for item in data:
        item_elem = ET.SubElement(root, item_name)
        for key, value in item.items():
            child = ET.SubElement(item_elem, key)
            if value is None:
                child.text = ""
            elif isinstance(value, dict) or isinstance(value, list):
                child.text = str(value)
            else:
                child.text = str(value)
    return ET.ElementTree(root)

def transform():
    print("Starting Transformation Phase...")
    for entity in config.API_ENDPOINTS.keys():
        json_path = os.path.join(config.JSON_DIR, f"{entity}.json")
        if not os.path.exists(json_path):
            print(f"Skipping {entity}, {json_path} not found.")
            continue
            
        print(f"Processing {entity}...")
        data = load_json(json_path)
        
        if entity == "products":
            data = flatten_products(data)
            
        df = pd.DataFrame(data)
        
        # Save CSV
        csv_path = os.path.join(config.CSV_DIR, f"{entity}.csv")
        df.to_csv(csv_path, index=False)
        print(f"  Saved to {csv_path}")
        
        # Save Parquet
        parquet_path = os.path.join(config.PARQUET_DIR, f"{entity}.parquet")
        for col in df.columns:
            if df[col].apply(type).nunique() > 1:
                df[col] = df[col].astype(str)
        df.to_parquet(parquet_path, index=False)
        print(f"  Saved to {parquet_path}")
        
        # Save XML
        xml_path = os.path.join(config.XML_DIR, f"{entity}.xml")
        xml_tree = json_to_xml(data, entity, entity[:-1] if entity.endswith('s') else 'item')
        xml_tree.write(xml_path, encoding="utf-8", xml_declaration=True)
        print(f"  Saved to {xml_path}")

if __name__ == "__main__":
    transform()
