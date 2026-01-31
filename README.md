# 🏥 Parkinson's Disease Prediction System with SQL Database

A comprehensive AI-powered early detection system for Parkinson's Disease using voice measurements, featuring complete SQL database integration for user management, prediction tracking, and analytics.

## 🌟 Features

### Core Functionality
- **AI-Powered Prediction**: Machine learning model trained on voice measurements
- **SQL Database Integration**: Complete SQLite database for data persistence
- **User Management**: Registration, login, and profile management
- **Prediction History**: Track all predictions over time
- **Analytics Dashboard**: Real-time insights and statistics
- **Interactive Visualizations**: Plotly-powered charts and graphs

### Database Features
- User profiles with personal information
- Prediction history tracking
- Voice measurements storage
- Model performance metrics
- User feedback system
- System logging
- Data export capabilities
- Database backup functionality

## 🗄️ Database Schema

### Tables

1. **users** - User account information
   - user_id, name, age, gender, email, phone, created_at

2. **predictions** - Prediction results
   - prediction_id, user_id, prediction_result, probabilities, confidence_level, prediction_date

3. **voice_measurements** - Voice data for each prediction
   - measurement_id, prediction_id, all 22 voice features

4. **model_metrics** - ML model performance tracking
   - metric_id, model_name, accuracy, precision, recall, f1_score, auc_score, training_date

5. **feedback** - User feedback on predictions
   - feedback_id, prediction_id, user_id, rating, comments, actual_diagnosis

6. **system_logs** - System event logging
   - log_id, log_type, log_message, log_date

## 📊 Voice Measurements (22 Features)

### Frequency Measures
- **Fo**: Average vocal fundamental frequency
- **Fhi**: Maximum vocal fundamental frequency
- **Flo**: Minimum vocal fundamental frequency

### Jitter Measures (Frequency Variation)
- **Jitter(%)**: Percentage variation in frequency
- **Jitter(Abs)**: Absolute variation in frequency
- **RAP**: Relative average perturbation
- **PPQ**: Five-point period perturbation quotient
- **DDP**: Average absolute difference of differences

### Shimmer Measures (Amplitude Variation)
- **Shimmer**: Local shimmer
- **Shimmer(dB)**: Shimmer in dB
- **APQ3**: Three-point amplitude perturbation quotient
- **APQ5**: Five-point amplitude perturbation quotient
- **APQ**: Amplitude perturbation quotient
- **DDA**: Average absolute difference

### Harmonic Measures
- **NHR**: Noise-to-harmonics ratio
- **HNR**: Harmonics-to-noise ratio

### Nonlinear Measures
- **RPDE**: Recurrence period density entropy
- **DFA**: Detrended fluctuation analysis
- **spread1, spread2**: Nonlinear fundamental frequency variation
- **D2**: Correlation dimension
- **PPE**: Pitch period entropy

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train the Model
```bash
python train_model.py
```

This will:
- Load the Parkinson's dataset
- Train the machine learning model
- Save the model, scaler, and metadata
- Generate performance metrics

### Step 3: Run the Application
```bash
streamlit run app.py
```

Or use the convenience scripts:

**Windows:**
```bash
run_app.bat
```

**Linux/Mac:**
```bash
bash run_app.sh
```

## 💻 Usage Guide

### 1. User Registration/Login
- Navigate to **User Profile** page
- Enter your details (name, email, age, gender)
- Click Register/Login
- Or continue as Guest (predictions won't be saved)

### 2. Making Predictions
- Go to **Prediction** page
- Enter the 22 voice measurement values
- Click **Predict**
- View results including:
  - Prediction result (Positive/Negative)
  - Probability scores
  - Confidence level
  - Visual gauge chart

### 3. Viewing History
- Navigate to **History** page
- View all your past predictions
- See trend analysis over time
- Track probability changes

### 4. Analytics
- Go to **Analytics** page
- View system-wide statistics
- See prediction distributions
- Analyze trends and patterns

### 5. Database Management
- Navigate to **Database** page
- View all database tables
- Export data to CSV
- Create database backups
- Monitor system logs

## 🏗️ Project Structure

```
parkinsons-prediction-system/
│
├── app.py                          # Main Streamlit application
├── database.py                     # Database management class
├── train_model.py                  # Model training script
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── parkinsons.data                 # Dataset
├── parkinsons_model.pkl           # Trained ML model
├── scaler.pkl                     # Feature scaler
├── model_metadata.pkl             # Model metadata
├── model_comparison.csv           # Performance metrics
│
├── parkinsons_predictions.db      # SQLite database (auto-created)
│
├── run_app.bat                    # Windows launcher
└── run_app.sh                     # Linux/Mac launcher
```

## 🔧 Technical Details

### Technology Stack
- **Frontend**: Streamlit
- **Backend**: Python 3.8+
- **Database**: SQLite3
- **ML Framework**: Scikit-learn
- **Visualization**: Plotly
- **Data Processing**: Pandas, NumPy

### Machine Learning Model
- **Algorithm**: Random Forest Classifier
- **Features**: 22 biomedical voice measurements
- **Target**: Binary classification (Parkinson's/Healthy)
- **Performance**: ~90%+ accuracy

## ⚠️ Important Disclaimer

**This system is for educational and research purposes only.**

- NOT intended for medical diagnosis or treatment
- Always consult qualified healthcare professionals
- Do not make medical decisions based solely on these predictions

## 🎯 Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Train model
python train_model.py

# Run application
streamlit run app.py
```

**Access the app**: Open browser to `http://localhost:8501`

---

Made with ❤️ for Healthcare AI Education
