#!/bin/bash

# =====================================================
# Django Development Server Starter
# =====================================================

echo ""
echo "╔═════════════════════════════════════════════════════╗"
echo "║  Starting Django Development Server...              ║"
echo "╚═════════════════════════════════════════════════════╝"
echo ""

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "[WARNING] Virtual environment not found"
    echo "[INFO] Run setup.sh first"
fi

# Start Django server
python manage.py runserver
