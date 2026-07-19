import extract
import transform
import load

def main():
    print("="*40)
    print(" API Analysis System - ETL Pipeline")
    print("="*40)
    
    extract.extract()
    print("-" * 40)
    transform.transform()
    print("-" * 40)
    load.load()
    
    print("="*40)
    print(" Pipeline Execution Complete!")
    print("="*40)

if __name__ == "__main__":
    main()
