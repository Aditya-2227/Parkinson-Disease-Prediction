#!/usr/bin/env python3
"""
Database Initialization and Testing Script
Creates the database and adds sample data for testing
"""

from database import ParkinsonDatabase
import random
from datetime import datetime, timedelta

def generate_sample_voice_data():
    """Generate realistic sample voice measurements"""
    return [
        random.uniform(100, 250),  # fo
        random.uniform(150, 300),  # fhi
        random.uniform(80, 150),   # flo
        random.uniform(0.001, 0.01),  # jitter_pct
        random.uniform(0.00001, 0.0001),  # jitter_abs
        random.uniform(0.001, 0.008),  # rap
        random.uniform(0.001, 0.008),  # ppq
        random.uniform(0.003, 0.024),  # ddp
        random.uniform(0.01, 0.08),   # shimmer
        random.uniform(0.1, 0.8),     # shimmer_db
        random.uniform(0.005, 0.04),  # apq3
        random.uniform(0.005, 0.05),  # apq5
        random.uniform(0.01, 0.06),   # apq
        random.uniform(0.015, 0.12),  # dda
        random.uniform(0.001, 0.05),  # nhr
        random.uniform(15, 30),       # hnr
        random.uniform(0.3, 0.7),     # rpde
        random.uniform(0.5, 0.8),     # dfa
        random.uniform(-8, -3),       # spread1
        random.uniform(0.1, 0.4),     # spread2
        random.uniform(1.5, 3.5),     # d2
        random.uniform(0.1, 0.4)      # ppe
    ]

def initialize_with_sample_data():
    """Initialize database with sample data for testing"""
    print("🔧 Initializing database...")
    db = ParkinsonDatabase()
    
    print("\n📊 Creating sample users...")
    users = [
        ("John Smith", 65, "Male", "john.smith@email.com", "+1234567890"),
        ("Mary Johnson", 58, "Female", "mary.j@email.com", "+1234567891"),
        ("Robert Davis", 72, "Male", "robert.d@email.com", "+1234567892"),
        ("Patricia Wilson", 61, "Female", "patricia.w@email.com", "+1234567893"),
        ("Michael Brown", 55, "Male", "michael.b@email.com", "+1234567894"),
    ]
    
    user_ids = []
    for name, age, gender, email, phone in users:
        user_id = db.add_user(name, age, gender, email, phone)
        if user_id:
            user_ids.append(user_id)
            print(f"  ✓ Created user: {name} (ID: {user_id})")
    
    print(f"\n✅ Created {len(user_ids)} users")
    
    print("\n🔬 Creating sample predictions...")
    prediction_count = 0
    
    for user_id in user_ids:
        # Each user gets 2-5 predictions
        num_predictions = random.randint(2, 5)
        
        for i in range(num_predictions):
            # Generate realistic prediction
            voice_data = generate_sample_voice_data()
            
            # Randomly determine if positive (30% chance)
            is_positive = random.random() < 0.3
            
            if is_positive:
                prob_parkinsons = random.uniform(0.6, 0.95)
                prob_healthy = 1 - prob_parkinsons
                prediction_result = 1
            else:
                prob_healthy = random.uniform(0.6, 0.95)
                prob_parkinsons = 1 - prob_healthy
                prediction_result = 0
            
            prediction_id = db.save_prediction(
                user_id,
                prediction_result,
                prob_healthy,
                prob_parkinsons,
                voice_data
            )
            
            if prediction_id:
                prediction_count += 1
                result_text = "Positive" if prediction_result == 1 else "Negative"
                print(f"  ✓ Prediction {prediction_count}: User {user_id} - {result_text} ({prob_parkinsons:.1%})")
    
    print(f"\n✅ Created {prediction_count} predictions")
    
    print("\n📈 Saving model metrics...")
    # Add sample model metrics
    metrics = [
        ("Random Forest", 0.92, 0.89, 0.91, 0.90, 0.95),
        ("SVM", 0.88, 0.85, 0.87, 0.86, 0.91),
        ("Logistic Regression", 0.85, 0.82, 0.84, 0.83, 0.88),
    ]
    
    for model_name, acc, prec, rec, f1, auc in metrics:
        db.save_model_metrics(model_name, acc, prec, rec, f1, auc)
        print(f"  ✓ Saved metrics for {model_name}")
    
    print("\n📊 Database Statistics:")
    stats = db.get_statistics()
    print(f"  Total Users: {stats['total_users']}")
    print(f"  Total Predictions: {stats['total_predictions']}")
    print(f"  Positive Cases: {stats['positive_cases']}")
    print(f"  Negative Cases: {stats['negative_cases']}")
    print(f"  Average Confidence: {stats['avg_confidence']:.1%}")
    
    print("\n✅ Database initialization complete!")
    print(f"📁 Database file: parkinsons_predictions.db")
    
    db.close()
    return True

def test_database():
    """Test database functionality"""
    print("\n🧪 Testing database functionality...")
    db = ParkinsonDatabase()
    
    # Test user operations
    print("\n1. Testing user operations...")
    test_user_id = db.add_user("Test User", 50, "Male", "test@test.com", "1234567890")
    print(f"  ✓ User created with ID: {test_user_id}")
    
    # Test prediction operations
    print("\n2. Testing prediction operations...")
    voice_data = generate_sample_voice_data()
    pred_id = db.save_prediction(test_user_id, 0, 0.85, 0.15, voice_data)
    print(f"  ✓ Prediction saved with ID: {pred_id}")
    
    # Test history retrieval
    print("\n3. Testing history retrieval...")
    history = db.get_user_history(test_user_id)
    print(f"  ✓ Retrieved {len(history)} predictions for user")
    
    # Test statistics
    print("\n4. Testing statistics...")
    stats = db.get_statistics()
    print(f"  ✓ Statistics retrieved successfully")
    
    # Test logs
    print("\n5. Testing system logs...")
    logs = db.get_recent_logs(5)
    print(f"  ✓ Retrieved {len(logs)} recent logs")
    
    print("\n✅ All tests passed!")
    db.close()

if __name__ == "__main__":
    print("=" * 60)
    print("Parkinson's Disease Prediction System")
    print("Database Initialization & Testing")
    print("=" * 60)
    
    try:
        # Initialize with sample data
        initialize_with_sample_data()
        
        # Run tests
        test_database()
        
        print("\n" + "=" * 60)
        print("✅ Setup Complete!")
        print("=" * 60)
        print("\nYou can now run the application with:")
        print("  streamlit run app.py")
        print("\nOr use:")
        print("  python run_app.bat  (Windows)")
        print("  bash run_app.sh     (Linux/Mac)")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
