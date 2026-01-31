# Installation Guide

## Complete Setup Instructions for Parkinson's Disease Prediction System

### 📋 Prerequisites

Before installation, ensure you have:

1. **Python 3.8 or higher**
   - Check: `python --version` or `python3 --version`
   - Download from: https://www.python.org/downloads/

2. **pip** (Python package installer)
   - Usually comes with Python
   - Check: `pip --version`

3. **Git** (optional, for cloning)
   - Check: `git --version`
   - Download from: https://git-scm.com/downloads

### 🚀 Quick Installation

#### Option 1: Using the Project Files

1. **Extract the project**
   ```bash
   unzip parkinsons-prediction-system.zip
   cd parkinsons-prediction-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database (optional - for testing)**
   ```bash
   python init_database.py
   ```

4. **Train the machine learning model**
   ```bash
   python train_model.py
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Access the app**
   - Open your browser to: http://localhost:8501

#### Option 2: Step-by-Step Installation

##### Windows

1. **Open Command Prompt or PowerShell**
   ```cmd
   cd path\to\parkinsons-prediction-system
   ```

2. **Create virtual environment (recommended)**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install packages**
   ```cmd
   pip install -r requirements.txt
   ```

4. **Initialize and run**
   ```cmd
   python init_database.py
   python train_model.py
   streamlit run app.py
   ```

Or simply double-click: `run_app.bat`

##### Linux/Mac

1. **Open Terminal**
   ```bash
   cd /path/to/parkinsons-prediction-system
   ```

2. **Create virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize and run**
   ```bash
   python init_database.py
   python train_model.py
   streamlit run app.py
   ```

Or simply run: `bash run_app.sh`

### 📦 What Gets Installed

The installation will create:

1. **Python Packages** (from requirements.txt):
   - streamlit - Web framework
   - scikit-learn - Machine learning
   - pandas - Data manipulation
   - numpy - Numerical computing
   - plotly - Interactive visualizations
   - matplotlib - Plotting library
   - seaborn - Statistical visualization

2. **Database Files**:
   - `parkinsons_predictions.db` - SQLite database

3. **Model Files**:
   - `parkinsons_model.pkl` - Trained ML model
   - `scaler.pkl` - Feature scaler
   - `model_metadata.pkl` - Model information
   - `model_comparison.csv` - Performance metrics

### 🔧 Troubleshooting

#### Issue: "pip not found"
**Solution:**
```bash
# Try python -m pip instead
python -m pip install -r requirements.txt
```

#### Issue: "Permission denied"
**Solution:**
```bash
# Use --user flag
pip install --user -r requirements.txt
```

#### Issue: "Module not found"
**Solution:**
```bash
# Reinstall requirements
pip install --force-reinstall -r requirements.txt
```

#### Issue: "Port 8501 already in use"
**Solution:**
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

#### Issue: "Database is locked"
**Solution:**
1. Close all instances of the app
2. Delete `parkinsons_predictions.db` if necessary
3. Run `python init_database.py` again

### ✅ Verification

After installation, verify everything works:

1. **Check Python packages**
   ```bash
   pip list | grep -E "streamlit|scikit|pandas|plotly"
   ```

2. **Check database**
   ```bash
   python -c "from database import ParkinsonDatabase; db = ParkinsonDatabase(); print('Database OK')"
   ```

3. **Check model files**
   ```bash
   ls -lh *.pkl
   ```

4. **Test the application**
   ```bash
   streamlit run app.py
   ```
   Then navigate to http://localhost:8501

### 📊 Sample Data

The `init_database.py` script creates sample data:
- 5 sample users
- 10-25 sample predictions
- Model performance metrics
- System logs

This is optional but helpful for testing.

### 🔄 Updating

To update the system:

1. **Update Python packages**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

2. **Retrain the model** (if dataset changes)
   ```bash
   python train_model.py
   ```

3. **Backup database** (before major changes)
   ```bash
   cp parkinsons_predictions.db parkinsons_predictions_backup.db
   ```

### 🗑️ Uninstallation

To remove the system:

1. **Deactivate virtual environment** (if used)
   ```bash
   deactivate
   ```

2. **Delete the project folder**
   ```bash
   rm -rf parkinsons-prediction-system
   ```

3. **Remove virtual environment** (if created separately)
   ```bash
   rm -rf venv
   ```

### 📞 Support

If you encounter issues:

1. Check this troubleshooting guide
2. Review error messages carefully
3. Ensure all prerequisites are met
4. Check Python version compatibility
5. Verify all files are present

### 🎯 Next Steps

After successful installation:

1. Read the README.md for usage instructions
2. Explore the User Profile page
3. Try making a prediction
4. Check the Analytics dashboard
5. Review the Database management tools

---

**Installation Complete!** 🎉

You're ready to use the Parkinson's Disease Prediction System.

Run: `streamlit run app.py` to start!
