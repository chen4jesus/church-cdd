import sys
from pathlib import Path

# Add the project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))

from app import data_loader

def verify_data():
    print("Verifying data compliance...")
    
    loaders = [
        ("Church Info", data_loader.get_church_info),
        ("History", data_loader.get_history),
        ("Fellowships", data_loader.get_fellowships),
        ("Ministries", data_loader.get_ministries),
        ("Sermons", data_loader.get_sermons),
    ]
    
    all_ok = True
    for name, loader in loaders:
        try:
            data = loader()
            if not data:
                print(f"[ERROR] {name}: Loaded data is empty or validation failed.")
                all_ok = False
            else:
                print(f"[OK] {name}")
        except Exception as e:
            print(f"[ERROR] {name}: {e}")
            all_ok = False
            
    if all_ok:
        print("\nAll data is compliant with JSON schemas!")
    else:
        print("\nSome data files are NOT compliant with JSON schemas.")
        sys.exit(1)

if __name__ == "__main__":
    verify_data()
