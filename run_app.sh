#!/bin/bash
# Parkinson's Disease Prediction System - Linux/Mac Launcher
# This script sets up and runs the application on Unix-based systems

echo "================================================"
echo "Parkinson's Disease Prediction System"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "[1/4] Checking Python installation..."
python3 --version
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "ERROR: pip3 is not installed"
    echo "Please install pip3"
    exit 1
fi

# Check if requirements are installed
echo "[2/4] Checking dependencies..."
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "Installing required packages..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install dependencies"
        exit 1
    fi
else
    echo "Dependencies already installed"
fi
echo ""

# Check if model files exist
echo "[3/4] Checking model files..."
if [ ! -f "parkinsons_model.pkl" ]; then
    echo "Model not found. Training model..."
    python3 train_model.py
    if [ $? -ne 0 ]; then
        echo "ERROR: Model training failed"
        exit 1
    fi
else
    echo "Model files found"
fi
echo ""

# Check if database exists
if [ ! -f "parkinsons_predictions.db" ]; then
    echo "Database not found. Do you want to create sample data? (y/n)"
    read -r create_sample
    if [ "$create_sample" = "y" ] || [ "$create_sample" = "Y" ]; then
        python3 init_database.py
    fi
fi
echo ""

# Start the application
echo "[4/4] Starting application..."
echo ""
echo "================================================"
echo "Application will open in your default browser"
echo "Press Ctrl+C to stop the server"
echo "================================================"
echo ""

streamlit run app.py

# Keep terminal open on error
if [ $? -ne 0 ]; then
    echo ""
    echo "Press Enter to exit..."
    read
fi
