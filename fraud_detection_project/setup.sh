#!/bin/bash

# =====================================================
# Fraudulent Credit Card Detection - Easy Setup Script
# =====================================================

echo ""
echo "╔═════════════════════════════════════════════════════════╗"
echo "║  FRAUD DETECTION - AUTOMATED SETUP                      ║"
echo "╚═════════════════════════════════════════════════════════╝"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 is not installed"
    echo "[INFO] Install via: brew install python3 (macOS) or apt install python3 (Linux)"
    exit 1
fi

echo "[OK] Python3 found"
echo ""

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "[STEP 1] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to create virtual environment"
        exit 1
    fi
    echo "[OK] Virtual environment created"
else
    echo "[OK] Virtual environment already exists"
fi

echo ""
echo "[STEP 2] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate virtual environment"
    exit 1
fi
echo "[OK] Virtual environment activated"

echo ""
echo "[STEP 3] Installing dependencies..."
pip install --upgrade pip --quiet
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies"
    exit 1
fi
echo "[OK] All dependencies installed"

echo ""
echo "[STEP 4] Training machine learning models..."
echo "[INFO] This may take 5-15 minutes..."
echo ""
python ml_model/train_model.py
if [ $? -ne 0 ]; then
    echo "[ERROR] Model training failed"
    echo "[INFO] Check:"
    echo "  1. Dataset files in 'datasets' folder"
    echo "  2. Dataset has 'is_fraud' or 'Class' column"
    echo "  3. Dataset has numeric features V1-V28 and Amount"
    exit 1
fi

echo ""
echo "╔═════════════════════════════════════════════════════════╗"
echo "║  SETUP COMPLETE!                                        ║"
echo "║                                                         ║"
echo "║  To start the Django server, run:                      ║"
echo "║  python manage.py runserver                            ║"
echo "║                                                         ║"
echo "║  Then open: http://localhost:8000                      ║"
echo "╚═════════════════════════════════════════════════════════╝"
echo ""
