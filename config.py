# Configuration File for Parkinson's Disease Prediction System

# Database Configuration
DATABASE_NAME = 'parkinsons_predictions.db'
BACKUP_DIRECTORY = 'backups/'

# Model Configuration
MODEL_FILE = 'parkinsons_model.pkl'
SCALER_FILE = 'scaler.pkl'
METADATA_FILE = 'model_metadata.pkl'

# Data Configuration
DATASET_FILE = 'parkinsons.data'

# Application Configuration
APP_TITLE = "Parkinson's Disease Prediction System"
APP_ICON = "🏥"
PAGE_LAYOUT = "wide"

# Streamlit Configuration
STREAMLIT_PORT = 8501
STREAMLIT_HOST = "localhost"

# Model Performance Thresholds
CONFIDENCE_VERY_HIGH = 0.9
CONFIDENCE_HIGH = 0.75
CONFIDENCE_MEDIUM = 0.6

# Feature Configuration
FEATURE_NAMES = [
    'Fo(Hz)', 'Fhi(Hz)', 'Flo(Hz)',
    'Jitter(%)', 'Jitter(Abs)', 'RAP', 'PPQ', 'DDP',
    'Shimmer', 'Shimmer(dB)', 'APQ3', 'APQ5', 'APQ', 'DDA',
    'NHR', 'HNR', 'RPDE', 'DFA', 'spread1', 'spread2', 'D2', 'PPE'
]

# Database Table Names
TABLE_USERS = 'users'
TABLE_PREDICTIONS = 'predictions'
TABLE_MEASUREMENTS = 'voice_measurements'
TABLE_METRICS = 'model_metrics'
TABLE_FEEDBACK = 'feedback'
TABLE_LOGS = 'system_logs'

# Export Configuration
EXPORT_DIRECTORY = 'exports/'
BACKUP_FORMAT = 'backup_%Y%m%d_%H%M%S.db'
CSV_EXPORT_FORMAT = '%s_export_%Y%m%d_%H%M%S.csv'

# Logging Configuration
LOG_LEVEL_INFO = 'INFO'
LOG_LEVEL_WARNING = 'WARNING'
LOG_LEVEL_ERROR = 'ERROR'

# UI Configuration
COLORS = {
    'primary': '#1f77b4',
    'positive': '#ff6b6b',
    'negative': '#51cf66',
    'warning': '#ffd43b',
    'error': '#ff6b6b'
}

# Visualization Configuration
CHART_HEIGHT_SMALL = 300
CHART_HEIGHT_MEDIUM = 400
CHART_HEIGHT_LARGE = 600

# Data Limits
MAX_RECORDS_DISPLAY = 100
MAX_LOGS_DISPLAY = 200
MAX_HISTORY_DAYS = 365

# Model Training Configuration
TEST_SIZE = 0.2
RANDOM_STATE = 42
CV_FOLDS = 5

# Feature Ranges (for validation)
FEATURE_RANGES = {
    'fo': (0.0, 300.0),
    'fhi': (0.0, 400.0),
    'flo': (0.0, 300.0),
    'jitter_pct': (0.0, 1.0),
    'jitter_abs': (0.0, 0.001),
    'hnr': (0.0, 40.0),
    'rpde': (0.0, 1.0),
    'dfa': (0.0, 1.0),
    'd2': (0.0, 5.0),
}

# System Messages
MSG_NO_MODEL = "⚠️ Model files not found. Please run train_model.py first!"
MSG_DB_INIT = "Database initialized successfully"
MSG_PREDICTION_SAVED = "✅ Prediction saved to database"
MSG_LOGIN_REQUIRED = "⚠️ Please login or continue as guest from User Profile page"

# Disclaimer
DISCLAIMER = """
**This system is for educational and research purposes only.**

- NOT intended for medical diagnosis or treatment
- Always consult qualified healthcare professionals
- Do not make medical decisions based solely on these predictions
- Early detection should be confirmed by clinical diagnosis
- Regular medical checkups are essential
"""
