import sqlite3
from datetime import datetime
import pandas as pd
import json

class ParkinsonDatabase:
    def __init__(self, db_name='parkinsons_predictions.db'):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.initialize_database()
    
    def connect(self):
        """Establish database connection"""
        self.conn = sqlite3.connect(self.db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        return self.conn
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
    
    def initialize_database(self):
        """Create all necessary tables"""
        self.connect()
        
        # Users table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            gender TEXT,
            email TEXT UNIQUE,
            phone TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Predictions table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            prediction_result INTEGER NOT NULL,
            probability_healthy REAL NOT NULL,
            probability_parkinsons REAL NOT NULL,
            confidence_level TEXT,
            prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
        ''')
        
        # Voice measurements table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS voice_measurements (
            measurement_id INTEGER PRIMARY KEY AUTOINCREMENT,
            prediction_id INTEGER NOT NULL,
            fo REAL, fhi REAL, flo REAL,
            jitter_pct REAL, jitter_abs REAL,
            rap REAL, ppq REAL, ddp REAL,
            shimmer REAL, shimmer_db REAL,
            apq3 REAL, apq5 REAL, apq REAL, dda REAL,
            nhr REAL, hnr REAL,
            rpde REAL, dfa REAL, spread1 REAL, spread2 REAL,
            d2 REAL, ppe REAL,
            FOREIGN KEY (prediction_id) REFERENCES predictions(prediction_id)
        )
        ''')
        
        # Model performance metrics table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS model_metrics (
            metric_id INTEGER PRIMARY KEY AUTOINCREMENT,
            model_name TEXT NOT NULL,
            accuracy REAL,
            precision_score REAL,
            recall_score REAL,
            f1_score REAL,
            auc_score REAL,
            training_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Feedback table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
            prediction_id INTEGER,
            user_id INTEGER,
            rating INTEGER CHECK(rating >= 1 AND rating <= 5),
            comments TEXT,
            actual_diagnosis INTEGER,
            feedback_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (prediction_id) REFERENCES predictions(prediction_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
        ''')
        
        # System logs table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS system_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            log_type TEXT NOT NULL,
            log_message TEXT NOT NULL,
            log_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        self.conn.commit()
        self.log_system_event("INFO", "Database initialized successfully")
    
    def add_user(self, name, age=None, gender=None, email=None, phone=None):
        """Add a new user"""
        try:
            self.cursor.execute('''
            INSERT INTO users (name, age, gender, email, phone)
            VALUES (?, ?, ?, ?, ?)
            ''', (name, age, gender, email, phone))
            self.conn.commit()
            user_id = self.cursor.lastrowid
            self.log_system_event("INFO", f"New user added: {name} (ID: {user_id})")
            return user_id
        except sqlite3.IntegrityError:
            # Email already exists, return existing user_id
            self.cursor.execute('SELECT user_id FROM users WHERE email = ?', (email,))
            result = self.cursor.fetchone()
            return result[0] if result else None
    
    def save_prediction(self, user_id, prediction_result, prob_healthy, prob_parkinsons, 
                       voice_data):
        """Save prediction and voice measurements"""
        try:
            # Determine confidence level
            max_prob = max(prob_healthy, prob_parkinsons)
            if max_prob >= 0.9:
                confidence = "Very High"
            elif max_prob >= 0.75:
                confidence = "High"
            elif max_prob >= 0.6:
                confidence = "Medium"
            else:
                confidence = "Low"
            
            # Insert prediction
            self.cursor.execute('''
            INSERT INTO predictions 
            (user_id, prediction_result, probability_healthy, probability_parkinsons, confidence_level)
            VALUES (?, ?, ?, ?, ?)
            ''', (user_id, prediction_result, prob_healthy, prob_parkinsons, confidence))
            
            prediction_id = self.cursor.lastrowid
            
            # Insert voice measurements
            self.cursor.execute('''
            INSERT INTO voice_measurements 
            (prediction_id, fo, fhi, flo, jitter_pct, jitter_abs, rap, ppq, ddp,
             shimmer, shimmer_db, apq3, apq5, apq, dda, nhr, hnr,
             rpde, dfa, spread1, spread2, d2, ppe)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (prediction_id, *voice_data))
            
            self.conn.commit()
            self.log_system_event("INFO", f"Prediction saved (ID: {prediction_id})")
            return prediction_id
        except Exception as e:
            self.log_system_event("ERROR", f"Error saving prediction: {str(e)}")
            return None
    
    def get_user_history(self, user_id):
        """Get all predictions for a user"""
        query = '''
        SELECT p.prediction_id, p.prediction_result, p.probability_parkinsons,
               p.confidence_level, p.prediction_date
        FROM predictions p
        WHERE p.user_id = ?
        ORDER BY p.prediction_date DESC
        '''
        df = pd.read_sql_query(query, self.conn, params=(user_id,))
        return df
    
    def get_all_predictions(self, limit=100):
        """Get all predictions with user info"""
        query = '''
        SELECT u.name, u.age, u.gender, p.prediction_result, 
               p.probability_parkinsons, p.confidence_level, p.prediction_date
        FROM predictions p
        LEFT JOIN users u ON p.user_id = u.user_id
        ORDER BY p.prediction_date DESC
        LIMIT ?
        '''
        df = pd.read_sql_query(query, self.conn, params=(limit,))
        return df
    
    def get_statistics(self):
        """Get database statistics"""
        stats = {}
        
        # Total predictions
        self.cursor.execute('SELECT COUNT(*) FROM predictions')
        stats['total_predictions'] = self.cursor.fetchone()[0]
        
        # Total users
        self.cursor.execute('SELECT COUNT(*) FROM users')
        stats['total_users'] = self.cursor.fetchone()[0]
        
        # Positive cases
        self.cursor.execute('SELECT COUNT(*) FROM predictions WHERE prediction_result = 1')
        stats['positive_cases'] = self.cursor.fetchone()[0]
        
        # Negative cases
        self.cursor.execute('SELECT COUNT(*) FROM predictions WHERE prediction_result = 0')
        stats['negative_cases'] = self.cursor.fetchone()[0]
        
        # Average confidence
        self.cursor.execute('''
        SELECT AVG(CASE 
            WHEN probability_healthy > probability_parkinsons 
            THEN probability_healthy 
            ELSE probability_parkinsons 
        END) FROM predictions
        ''')
        result = self.cursor.fetchone()[0]
        stats['avg_confidence'] = result if result else 0
        
        return stats
    
    def add_feedback(self, prediction_id, user_id, rating, comments=None, actual_diagnosis=None):
        """Add user feedback"""
        try:
            self.cursor.execute('''
            INSERT INTO feedback (prediction_id, user_id, rating, comments, actual_diagnosis)
            VALUES (?, ?, ?, ?, ?)
            ''', (prediction_id, user_id, rating, comments, actual_diagnosis))
            self.conn.commit()
            self.log_system_event("INFO", f"Feedback added for prediction {prediction_id}")
            return True
        except Exception as e:
            self.log_system_event("ERROR", f"Error adding feedback: {str(e)}")
            return False
    
    def save_model_metrics(self, model_name, accuracy, precision, recall, f1, auc):
        """Save model performance metrics"""
        try:
            self.cursor.execute('''
            INSERT INTO model_metrics 
            (model_name, accuracy, precision_score, recall_score, f1_score, auc_score)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (model_name, accuracy, precision, recall, f1, auc))
            self.conn.commit()
            self.log_system_event("INFO", f"Model metrics saved: {model_name}")
            return True
        except Exception as e:
            self.log_system_event("ERROR", f"Error saving metrics: {str(e)}")
            return False
    
    def get_model_performance_history(self):
        """Get model performance over time"""
        query = '''
        SELECT model_name, accuracy, precision_score, recall_score, 
               f1_score, auc_score, training_date
        FROM model_metrics
        ORDER BY training_date DESC
        '''
        df = pd.read_sql_query(query, self.conn)
        return df
    
    def log_system_event(self, log_type, message):
        """Log system events"""
        try:
            self.cursor.execute('''
            INSERT INTO system_logs (log_type, log_message)
            VALUES (?, ?)
            ''', (log_type, message))
            self.conn.commit()
        except:
            pass  # Silent fail for logging
    
    def get_recent_logs(self, limit=50):
        """Get recent system logs"""
        query = '''
        SELECT log_type, log_message, log_date
        FROM system_logs
        ORDER BY log_date DESC
        LIMIT ?
        '''
        df = pd.read_sql_query(query, self.conn, params=(limit,))
        return df
    
    def export_to_csv(self, table_name, output_file):
        """Export table to CSV"""
        try:
            df = pd.read_sql_query(f'SELECT * FROM {table_name}', self.conn)
            df.to_csv(output_file, index=False)
            self.log_system_event("INFO", f"Table {table_name} exported to {output_file}")
            return True
        except Exception as e:
            self.log_system_event("ERROR", f"Error exporting table: {str(e)}")
            return False
    
    def backup_database(self, backup_file):
        """Create database backup"""
        try:
            import shutil
            shutil.copy2(self.db_name, backup_file)
            self.log_system_event("INFO", f"Database backed up to {backup_file}")
            return True
        except Exception as e:
            self.log_system_event("ERROR", f"Error backing up database: {str(e)}")
            return False
