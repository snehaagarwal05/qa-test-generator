#!/bin/bash

echo "===================================="
echo "QA Test Case Generator Setup"
echo "===================================="
echo ""

echo "Step 1: Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    echo "Please ensure Python 3.9+ is installed"
    exit 1
fi
echo "Virtual environment created successfully!"
echo ""

echo "Step 2: Activating virtual environment..."
source venv/bin/activate
echo ""

echo "Step 3: Installing dependencies..."
echo "This may take 10-15 minutes on first run..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo ""

echo "Step 4: Creating test_cases directory..."
mkdir -p test_cases
echo ""

echo "===================================="
echo "Setup Complete!"
echo "===================================="
echo ""
echo "To run the application:"
echo "1. Run: source venv/bin/activate"
echo "2. Run: python app.py"
echo "3. Open browser: http://localhost:5000"
echo ""