"""
Project Setup Verification Script
Verifies all components are properly configured
"""

import os
import sys
from pathlib import Path

def check_project_structure():
    """Verify project directory structure."""
    print("\n" + "="*60)
    print("PROJECT STRUCTURE VERIFICATION".center(60))
    print("="*60 + "\n")
    
    project_root = Path(__file__).parent
    
    required_dirs = [
        'fraud_detection',
        'detector',
        'detector/templates',
        'detector/static/css',
        'detector/static/images',
        'detector/static/js',
        'ml_model',
        'datasets',
    ]
    
    print("[CHECKING] Directory Structure:\n")
    all_exist = True
    for directory in required_dirs:
        path = project_root / directory
        exists = path.exists()
        status = "✓" if exists else "✗"
        print(f"{status} {directory}")
        if not exists:
            all_exist = False
    
    if all_exist:
        print("\n✓ All required directories exist!\n")
    else:
        print("\n✗ Some directories are missing!\n")
        return False
    
    return True

def check_files():
    """Verify essential files exist."""
    print("[CHECKING] Essential Files:\n")
    
    project_root = Path(__file__).parent
    
    required_files = {
        'Django Files': [
            'manage.py',
            'fraud_detection/settings.py',
            'fraud_detection/urls.py',
            'fraud_detection/wsgi.py',
            'detector/views.py',
            'detector/urls.py',
        ],
        'ML Files': [
            'ml_model/train_model.py',
        ],
        'Templates': [
            'detector/templates/base.html',
            'detector/templates/home.html',
            'detector/templates/predict.html',
            'detector/templates/result.html',
            'detector/templates/performance.html',
            'detector/templates/error.html',
        ],
        'Static Files': [
            'detector/static/css/styles.css',
        ],
        'Config Files': [
            'requirements.txt',
            'README.md',
            'QUICKSTART.md',
        ]
    }
    
    all_exist = True
    for category, files in required_files.items():
        print(f"[{category}]")
        for filename in files:
            path = project_root / filename
            exists = path.exists()
            status = "✓" if exists else "✗"
            print(f"  {status} {filename}")
            if not exists:
                all_exist = False
        print()
    
    return all_exist

def check_datasets():
    """Check for dataset files."""
    print("[CHECKING] Datasets:\n")
    
    datasets_dir = Path(__file__).parent / 'datasets'
    supported_files = [
        'credit_card_fraud_encoded.csv',
        'dataset.csv',
        'creditcard.csv',
        'test.csv'
    ]
    
    if not datasets_dir.exists():
        print("✗ datasets/ directory not found!\n")
        return False
    
    found_any = False
    for filename in supported_files:
        path = datasets_dir / filename
        if path.exists():
            size_mb = path.stat().st_size / (1024 * 1024)
            print(f"✓ {filename} ({size_mb:.2f} MB)")
            found_any = True
        else:
            print(f"  {filename} (not found)")
    
    print()
    if found_any:
        return True
    else:
        print("✗ No datasets found in datasets/ folder!\n")
        return False

def check_dependencies():
    """Check if key packages are installed."""
    print("[CHECKING] Key Dependencies:\n")
    
    packages = [
        'django',
        'sklearn',
        'xgboost',
        'pandas',
        'numpy',
        'matplotlib',
        'joblib',
        'imblearn',
    ]
    
    all_installed = True
    for package in packages:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (NOT INSTALLED)")
            all_installed = False
    
    print()
    if not all_installed:
        print("Install missing packages with: pip install -r requirements.txt\n")
    
    return all_installed

def main():
    """Main verification function."""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + "FRAUD DETECTION SYSTEM - PROJECT VERIFICATION".center(58) + "║")
    print("╚" + "="*58 + "╝")
    
    checks = [
        ("Project Structure", check_project_structure),
        ("Essential Files", check_files),
        ("Datasets", check_datasets),
        ("Dependencies", check_dependencies),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"✗ Error checking {name}: {str(e)}\n")
            results.append((name, False))
    
    # Summary
    print("="*60)
    print("VERIFICATION SUMMARY".center(60))
    print("="*60 + "\n")
    
    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status} - {name}")
        if not result:
            all_passed = False
    
    print("\n" + "="*60)
    
    if all_passed:
        print("\n✅ ALL CHECKS PASSED!")
        print("\nYour project is ready! Next steps:")
        print("1. Train models: python ml_model/train_model.py")
        print("2. Start server: python manage.py runserver")
        print("3. Open browser: http://localhost:8000")
    else:
        print("\n⚠️  SOME CHECKS FAILED!")
        print("\nPlease address the issues above before proceeding.")
    
    print()
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())
