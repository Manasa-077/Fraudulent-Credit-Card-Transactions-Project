"""
Data Preparation Helper Script
Extracts and validates credit card fraud datasets
"""

import os
import pandas as pd
import zipfile
from pathlib import Path

def prepare_datasets():
    """Prepare and validate datasets for training."""
    
    datasets_dir = Path('datasets')
    datasets_dir.mkdir(exist_ok=True)
    
    print("╔═════════════════════════════════════════════════╗")
    print("║  DATASET PREPARATION HELPER                    ║")
    print("╚═════════════════════════════════════════════════╝\n")
    
    # List of dataset files to check
    supported_files = [
        'credit_card_fraud_encoded.csv',
        'dataset.csv',
        'creditcard.csv'
    ]
    
    print("[INFO] Looking for datasets in 'datasets' folder...\n")
    
    found_datasets = []
    for filename in supported_files:
        filepath = datasets_dir / filename
        if filepath.exists():
            try:
                df = pd.read_csv(filepath)
                print(f"✓ Found: {filename}")
                print(f"  └─ Shape: {df.shape[0]} rows × {df.shape[1]} columns")
                
                # Check for required columns
                has_target = 'is_fraud' in df.columns or 'Class' in df.columns
                has_features = any(col.startswith('V') for col in df.columns) or len(df.columns) > 5
                
                if has_target and has_features:
                    print(f"  └─ Status: ✅ Compatible\n")
                    found_datasets.append(filename)
                else:
                    print(f"  └─ Status: ⚠ Might not have correct columns\n")
            except Exception as e:
                print(f"✗ Error reading {filename}: {str(e)}\n")
    
    if found_datasets:
        print(f"\n[SUCCESS] Found {len(found_datasets)} compatible dataset(s)")
        print("[INFO] Ready for training! Run: python ml_model/train_model.py")
    else:
        print("\n[WARNING] No compatible datasets found!")
        print("[INFO] Please place your dataset in 'datasets' folder")
        print("\nSupported filenames:")
        for f in supported_files:
            print(f"  • {f}")
        print("\nDataset Requirements:")
        print("  • Must have 'is_fraud' or 'Class' column (target)")
        print("  • Should have numeric features (V1-V28 or PCA features)")
        print("  • Should have 'Amount' column for transaction amount")
    
    return found_datasets

if __name__ == '__main__':
    prepare_datasets()
