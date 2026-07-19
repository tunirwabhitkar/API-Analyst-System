import os
import json
import oracledb
import config

def get_connection():
    try:
        connection = oracledb.connect(
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            dsn=f"{config.DB_HOST}:{config.DB_PORT}/{config.DB_SERVICE_NAME}"
        )
        return connection
    except Exception as e:
        print(f"Failed to connect to Oracle DB: {e}")
        return None

def drop_table(cursor, table_name):
    try:
        cursor.execute(f"DROP TABLE {table_name}")
        print(f"Dropped existing table {table_name}")
    except oracledb.DatabaseError as e:
        error, = e.args
        if error.code != 942: # 942 is "table or view does not exist"
            print(f"Error dropping {table_name}: {e}")

def create_tables(cursor):
    tables = {
        "categories": """
            CREATE TABLE categories (
                id NUMBER PRIMARY KEY,
                name VARCHAR2(255),
                slug VARCHAR2(255),
                image VARCHAR2(1000),
                creationAt VARCHAR2(100),
                updatedAt VARCHAR2(100)
            )
        """,
        "users": """
            CREATE TABLE users (
                id NUMBER PRIMARY KEY,
                email VARCHAR2(255),
                password VARCHAR2(255),
                name VARCHAR2(255),
                role VARCHAR2(50),
                avatar VARCHAR2(1000),
                creationAt VARCHAR2(100),
                updatedAt VARCHAR2(100)
            )
        """,
        "products": """
            CREATE TABLE products (
                id NUMBER PRIMARY KEY,
                title VARCHAR2(500),
                slug VARCHAR2(500),
                price NUMBER,
                description CLOB,
                category_id NUMBER,
                category_name VARCHAR2(255),
                images VARCHAR2(4000),
                creationAt VARCHAR2(100),
                updatedAt VARCHAR2(100)
            )
        """
    }
    
    for name, sql in tables.items():
        drop_table(cursor, name)
        cursor.execute(sql)
        print(f"Created table {name}")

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

def load():
    print("Starting Load Phase...")
    conn = get_connection()
    if not conn:
        print("Skipping DB load due to connection failure.")
        return
        
    cursor = conn.cursor()
    create_tables(cursor)
    
    entities = ["categories", "users", "products"]
    for entity in entities:
        json_path = os.path.join(config.JSON_DIR, f"{entity}.json")
        if not os.path.exists(json_path):
            print(f"File {json_path} not found. Skipping...")
            continue
            
        with open(json_path, 'r') as f:
            data = json.load(f)
            
        if entity == "products":
            data = flatten_products(data)
            
        if not data:
            continue
            
        # Dynamically build INSERT statement based on keys
        keys = list(data[0].keys())
        placeholders = [f":{i+1}" for i in range(len(keys))]
        sql = f"INSERT INTO {entity} ({', '.join(keys)}) VALUES ({', '.join(placeholders)})"
        
        # Extract values as list of tuples
        values = []
        for row in data:
            values.append(tuple(row.get(k) for k in keys))
            
        try:
            cursor.executemany(sql, values)
            conn.commit()
            print(f"Inserted {cursor.rowcount} rows into {entity}")
        except Exception as e:
            print(f"Error inserting into {entity}: {e}")
            conn.rollback()

    cursor.close()
    conn.close()

if __name__ == "__main__":
    load()
