import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go
import plotly.express as px
import os
from datetime import datetime
from database import ParkinsonDatabase

st.set_page_config(page_title="Parkinson's Disease Predictor", page_icon="🏥", layout="wide")

st.markdown("""<style>
.main {padding: 0rem 1rem;}
h1 {color: #1f77b4;}
.prediction-box {padding: 2rem; border-radius: 10px; margin: 1rem 0;}
.healthy {background-color: #d4edda; border: 2px solid #28a745;}
.parkinsons {background-color: #f8d7da; border: 2px solid #dc3545;}
.stat-card {
    background-color: #f0f2f6;
    padding: 1.5rem;
    border-radius: 10px;
    text-align: center;
    margin: 0.5rem 0;
}
.stat-number {
    font-size: 2.5rem;
    font-weight: bold;
    color: #1f77b4;
}
.stat-label {
    font-size: 1rem;
    color: #666;
}
</style>""", unsafe_allow_html=True)

@st.cache_resource
def get_database():
    """Initialize and return database instance"""
    return ParkinsonDatabase()

@st.cache_resource
def load_model_artifacts():
    try:
        with open('parkinsons_model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('model_metadata.pkl', 'rb') as f:
            metadata = pickle.load(f)
        return model, scaler, metadata
    except FileNotFoundError:
        st.error("⚠️ Run train_model.py first!")
        return None, None, None

def create_gauge(probability):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=probability * 100,
        title={'text': "Parkinson's Probability (%)"},
        gauge={'axis': {'range': [None, 100]},
               'bar': {'color': "darkred" if probability > 0.5 else "darkgreen"},
               'steps': [{'range': [0, 30], 'color': "lightgreen"},
                        {'range': [30, 70], 'color': "lightyellow"},
                        {'range': [70, 100], 'color': "lightcoral"}]}
    ))
    fig.update_layout(height=300)
    return fig

def create_trend_chart(db):
    """Create prediction trend chart"""
    predictions_df = db.get_all_predictions(limit=50)
    if len(predictions_df) > 0:
        predictions_df['prediction_date'] = pd.to_datetime(predictions_df['prediction_date'])
        predictions_df['date'] = predictions_df['prediction_date'].dt.date
        
        daily_counts = predictions_df.groupby(['date', 'prediction_result']).size().unstack(fill_value=0)
        
        fig = go.Figure()
        if 0 in daily_counts.columns:
            fig.add_trace(go.Scatter(x=daily_counts.index, y=daily_counts[0],
                                    mode='lines+markers', name='Negative',
                                    line=dict(color='green')))
        if 1 in daily_counts.columns:
            fig.add_trace(go.Scatter(x=daily_counts.index, y=daily_counts[1],
                                    mode='lines+markers', name='Positive',
                                    line=dict(color='red')))
        
        fig.update_layout(title='Prediction Trends Over Time',
                         xaxis_title='Date', yaxis_title='Count',
                         height=400)
        return fig
    return None

def main():
    st.title("🏥 Parkinson's Disease Prediction System")
    st.markdown("### AI-Powered Early Detection Using Voice Measurements with SQL Database")
    st.markdown("---")
    
    # Initialize database
    db = get_database()
    
    model, scaler, metadata = load_model_artifacts()
    if model is None:
        st.stop()
    
    # Initialize session state for user
    if 'user_id' not in st.session_state:
        st.session_state.user_id = None
    if 'user_name' not in st.session_state:
        st.session_state.user_name = None
    
    with st.sidebar:
        st.image("https://img.icons8.com/color/96/000000/brain.png", width=100)
        st.title("Navigation")
        page = st.radio("Choose:", ["🏠 Home", "👤 User Profile", "🔬 Prediction", 
                                    "📊 Analytics", "📈 History", "💾 Database", "ℹ️ Info"])
        st.markdown("---")
        st.info(f"**Model**: {metadata['model_name']}")
        
        # User info
        if st.session_state.user_id:
            st.success(f"👤 {st.session_state.user_name}")
            if st.button("Logout"):
                st.session_state.user_id = None
                st.session_state.user_name = None
                st.rerun()

    if page == "🏠 Home":
        st.header("Welcome to Parkinson's Disease Prediction System!")
        
        # Display statistics
        stats = db.get_statistics()
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{stats['total_predictions']}</div>
                <div class="stat-label">Total Predictions</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{stats['total_users']}</div>
                <div class="stat-label">Registered Users</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{stats['positive_cases']}</div>
                <div class="stat-label">Positive Cases</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{stats['avg_confidence']:.1%}</div>
                <div class="stat-label">Avg Confidence</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 🎯 Features:
            - High accuracy ML prediction
            - Real-time analysis with SQL database
            - User profile management
            - Prediction history tracking
            - Interactive visualizations
            - Performance analytics
            
            ### 📋 How to Use:
            1. Create/Login to **User Profile**
            2. Go to **Prediction** page
            3. Enter voice measurements
            4. Click **Predict**
            5. Review and save results
            6. View history in **History** page
            """)
        
        with col2:
            # Prediction distribution
            if stats['total_predictions'] > 0:
                fig = go.Figure(data=[go.Pie(
                    labels=['Negative', 'Positive'],
                    values=[stats['negative_cases'], stats['positive_cases']],
                    marker=dict(colors=['#51cf66', '#ff6b6b'])
                )])
                fig.update_layout(title='Prediction Distribution', height=300)
                st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Trend chart
        trend_fig = create_trend_chart(db)
        if trend_fig:
            st.plotly_chart(trend_fig, use_container_width=True)
        
        st.markdown("---")
        
        # Model performance
        if os.path.exists('model_comparison.csv'):
            st.subheader("📈 Model Performance Metrics")
            st.dataframe(pd.read_csv('model_comparison.csv'), use_container_width=True)
        
        st.warning("### ⚠️ Disclaimer:\nThis system is for educational purposes only. Not intended for medical diagnosis. Always consult healthcare professionals.")
    
    elif page == "👤 User Profile":
        st.header("User Profile Management")
        
        if st.session_state.user_id:
            st.success(f"✅ Logged in as: {st.session_state.user_name}")
            
            # Get user history
            history_df = db.get_user_history(st.session_state.user_id)
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total Predictions", len(history_df))
            with col2:
                if len(history_df) > 0:
                    positive_rate = (history_df['prediction_result'].sum() / len(history_df)) * 100
                    st.metric("Positive Rate", f"{positive_rate:.1f}%")
            
            if len(history_df) > 0:
                st.subheader("Recent Predictions")
                history_df['prediction_date'] = pd.to_datetime(history_df['prediction_date'])
                history_df['Result'] = history_df['prediction_result'].map({0: '✅ Negative', 1: '⚠️ Positive'})
                history_df['Probability'] = history_df['probability_parkinsons'].apply(lambda x: f"{x:.2%}")
                
                display_df = history_df[['Result', 'Probability', 'confidence_level', 'prediction_date']]
                display_df.columns = ['Result', 'Probability', 'Confidence', 'Date']
                st.dataframe(display_df, use_container_width=True)
        else:
            tab1, tab2 = st.tabs(["Login/Register", "Guest Mode"])
            
            with tab1:
                st.subheader("Create Account or Login")
                
                with st.form("user_form"):
                    name = st.text_input("Name*", placeholder="Enter your full name")
                    email = st.text_input("Email*", placeholder="your.email@example.com")
                    col1, col2 = st.columns(2)
                    age = col1.number_input("Age", min_value=1, max_value=120, value=30)
                    gender = col2.selectbox("Gender", ["Male", "Female", "Other", "Prefer not to say"])
                    phone = st.text_input("Phone (Optional)", placeholder="+1234567890")
                    
                    submitted = st.form_submit_button("Register/Login", use_container_width=True)
                
                if submitted:
                    if name and email:
                        user_id = db.add_user(name, age, gender, email, phone)
                        if user_id:
                            st.session_state.user_id = user_id
                            st.session_state.user_name = name
                            st.success(f"✅ Welcome, {name}!")
                            st.rerun()
                        else:
                            st.error("Error creating account. Please try again.")
                    else:
                        st.error("Please fill in all required fields (Name and Email)")
            
            with tab2:
                st.info("You can use the system without an account, but predictions won't be saved.")
                if st.button("Continue as Guest", use_container_width=True):
                    st.session_state.user_id = -1  # Guest user
                    st.session_state.user_name = "Guest"
                    st.success("Continuing as guest...")
                    st.rerun()
    
    elif page == "🔬 Prediction":
        st.header("Make a Prediction")
        
        if not st.session_state.user_id:
            st.warning("⚠️ Please login or continue as guest from User Profile page")
            st.stop()
        
        with st.form("prediction"):
            st.subheader("Voice Measurements")
            
            col1, col2, col3 = st.columns(3)
            fo = col1.number_input("Fo(Hz)", 0.0, 300.0, 150.0, help="Average vocal fundamental frequency")
            fhi = col2.number_input("Fhi(Hz)", 0.0, 400.0, 200.0, help="Maximum vocal fundamental frequency")
            flo = col3.number_input("Flo(Hz)", 0.0, 300.0, 100.0, help="Minimum vocal fundamental frequency")
            
            st.markdown("#### Jitter Measurements")
            col1, col2, col3, col4, col5 = st.columns(5)
            jit_pct = col1.number_input("Jitter(%)", 0.0, 1.0, 0.005, format="%.6f")
            jit_abs = col2.number_input("Jitter(Abs)", 0.0, 0.001, 0.00003, format="%.8f")
            rap = col3.number_input("RAP", 0.0, 1.0, 0.003, format="%.6f")
            ppq = col4.number_input("PPQ", 0.0, 1.0, 0.003, format="%.6f")
            ddp = col5.number_input("DDP", 0.0, 1.0, 0.009, format="%.6f")
            
            st.markdown("#### Shimmer Measurements")
            col1, col2, col3, col4, col5, col6 = st.columns(6)
            shimmer = col1.number_input("Shimmer", 0.0, 1.0, 0.03, format="%.5f")
            shim_db = col2.number_input("Shimmer(dB)", 0.0, 5.0, 0.3)
            apq3 = col3.number_input("APQ3", 0.0, 1.0, 0.015, format="%.5f")
            apq5 = col4.number_input("APQ5", 0.0, 1.0, 0.02, format="%.5f")
            apq = col5.number_input("APQ", 0.0, 1.0, 0.025, format="%.5f")
            dda = col6.number_input("DDA", 0.0, 1.0, 0.045, format="%.5f")
            
            st.markdown("#### Other Measurements")
            col1, col2 = st.columns(2)
            nhr = col1.number_input("NHR", 0.0, 1.0, 0.02, format="%.5f", help="Noise-to-Harmonics Ratio")
            hnr = col2.number_input("HNR", 0.0, 40.0, 22.0, help="Harmonics-to-Noise Ratio")
            
            col1, col2, col3 = st.columns(3)
            rpde = col1.number_input("RPDE", 0.0, 1.0, 0.5, format="%.6f", help="Recurrence Period Density Entropy")
            dfa = col2.number_input("DFA", 0.0, 1.0, 0.7, format="%.6f", help="Detrended Fluctuation Analysis")
            d2 = col3.number_input("D2", 0.0, 5.0, 2.5, help="Correlation Dimension")
            
            col1, col2, col3 = st.columns(3)
            spread1 = col1.number_input("spread1", -10.0, 0.0, -5.0)
            spread2 = col2.number_input("spread2", 0.0, 1.0, 0.2)
            ppe = col3.number_input("PPE", 0.0, 1.0, 0.25, help="Pitch Period Entropy")
            
            col1, col2 = st.columns([3, 1])
            with col2:
                submitted = st.form_submit_button("🔍 Predict", use_container_width=True)
        
        if submitted:
            # Create feature array
            features = np.array([[fo, fhi, flo, jit_pct, jit_abs, rap, ppq, ddp,
                                shimmer, shim_db, apq3, apq5, apq, dda, nhr, hnr,
                                rpde, dfa, spread1, spread2, d2, ppe]])
            
            # Make prediction
            features_scaled = scaler.transform(features)
            prediction = model.predict(features_scaled)[0]
            probability = model.predict_proba(features_scaled)[0]
            
            # Save to database (if not guest)
            prediction_id = None
            if st.session_state.user_id != -1:
                voice_data = [fo, fhi, flo, jit_pct, jit_abs, rap, ppq, ddp,
                            shimmer, shim_db, apq3, apq5, apq, dda, nhr, hnr,
                            rpde, dfa, spread1, spread2, d2, ppe]
                prediction_id = db.save_prediction(
                    st.session_state.user_id, 
                    int(prediction), 
                    float(probability[0]), 
                    float(probability[1]),
                    voice_data
                )
            
            st.markdown("---")
            st.header("📊 Prediction Results")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if prediction == 1:
                    st.markdown("""<div class="prediction-box parkinsons">
                    <h2 style="color: #721c24;">⚠️ Positive Result</h2>
                    <p><strong>The model predicts a likelihood of Parkinson's Disease.</strong></p>
                    <p>It is strongly recommended to consult with a neurologist for proper diagnosis.</p>
                    </div>""", unsafe_allow_html=True)
                else:
                    st.markdown("""<div class="prediction-box healthy">
                    <h2 style="color: #155724;">✓ Negative Result</h2>
                    <p><strong>The model predicts no signs of Parkinson's Disease.</strong></p>
                    <p>Continue regular health checkups and monitoring.</p>
                    </div>""", unsafe_allow_html=True)
                
                st.markdown("### Probability Scores")
                col_a, col_b = st.columns(2)
                col_a.metric("Parkinson's Probability", f"{probability[1]:.2%}")
                col_b.metric("Healthy Probability", f"{probability[0]:.2%}")
                
                # Confidence level
                max_prob = max(probability)
                if max_prob >= 0.9:
                    confidence = "🟢 Very High"
                elif max_prob >= 0.75:
                    confidence = "🟡 High"
                elif max_prob >= 0.6:
                    confidence = "🟠 Medium"
                else:
                    confidence = "🔴 Low"
                
                st.info(f"**Confidence Level:** {confidence}")
                
                if prediction_id and st.session_state.user_id != -1:
                    st.success(f"✅ Prediction saved to database (ID: {prediction_id})")
                elif st.session_state.user_id == -1:
                    st.warning("⚠️ Guest mode: Prediction not saved")
            
            with col2:
                st.plotly_chart(create_gauge(probability[1]), use_container_width=True)
                
                # Feature importance visualization
                feature_names = ['Fo', 'Fhi', 'Flo', 'Jitter%', 'Jitter(Abs)', 'RAP', 'PPQ', 'DDP',
                               'Shimmer', 'Shimmer(dB)', 'APQ3', 'APQ5', 'APQ', 'DDA', 'NHR', 'HNR',
                               'RPDE', 'DFA', 'spread1', 'spread2', 'D2', 'PPE']
                
                # Create a simple feature value chart
                fig = go.Figure(data=[
                    go.Bar(x=feature_names[:10], y=features[0][:10])
                ])
                fig.update_layout(title='Top 10 Feature Values', height=300)
                st.plotly_chart(fig, use_container_width=True)
    
    elif page == "📊 Analytics":
        st.header("System Analytics & Insights")
        
        stats = db.get_statistics()
        predictions_df = db.get_all_predictions(limit=1000)
        
        if len(predictions_df) == 0:
            st.info("No predictions available yet. Make some predictions to see analytics.")
            st.stop()
        
        # Overview metrics
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Predictions", stats['total_predictions'])
        col2.metric("Positive Cases", stats['positive_cases'])
        col3.metric("Negative Cases", stats['negative_cases'])
        
        if stats['total_predictions'] > 0:
            positive_rate = (stats['positive_cases'] / stats['total_predictions']) * 100
            col4.metric("Positive Rate", f"{positive_rate:.1f}%")
        
        st.markdown("---")
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            # Prediction distribution
            fig = go.Figure(data=[go.Pie(
                labels=['Negative', 'Positive'],
                values=[stats['negative_cases'], stats['positive_cases']],
                marker=dict(colors=['#51cf66', '#ff6b6b'])
            )])
            fig.update_layout(title='Prediction Distribution')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Confidence level distribution
            confidence_counts = predictions_df['confidence_level'].value_counts()
            fig = go.Figure(data=[go.Bar(
                x=confidence_counts.index,
                y=confidence_counts.values,
                marker_color=['green', 'yellow', 'orange', 'red']
            )])
            fig.update_layout(title='Confidence Level Distribution')
            st.plotly_chart(fig, use_container_width=True)
        
        # Trend over time
        trend_fig = create_trend_chart(db)
        if trend_fig:
            st.plotly_chart(trend_fig, use_container_width=True)
        
        # Age distribution (if available)
        if 'age' in predictions_df.columns:
            fig = px.histogram(predictions_df, x='age', color='prediction_result',
                             title='Age Distribution by Prediction Result',
                             labels={'prediction_result': 'Result'},
                             color_discrete_map={0: 'green', 1: 'red'})
            st.plotly_chart(fig, use_container_width=True)
        
        # Gender distribution (if available)
        if 'gender' in predictions_df.columns:
            gender_stats = predictions_df.groupby(['gender', 'prediction_result']).size().unstack(fill_value=0)
            fig = go.Figure(data=[
                go.Bar(name='Negative', x=gender_stats.index, y=gender_stats[0] if 0 in gender_stats.columns else []),
                go.Bar(name='Positive', x=gender_stats.index, y=gender_stats[1] if 1 in gender_stats.columns else [])
            ])
            fig.update_layout(title='Predictions by Gender', barmode='group')
            st.plotly_chart(fig, use_container_width=True)
    
    elif page == "📈 History":
        st.header("Prediction History")
        
        if not st.session_state.user_id or st.session_state.user_id == -1:
            st.warning("⚠️ Please login to view your prediction history")
            st.stop()
        
        history_df = db.get_user_history(st.session_state.user_id)
        
        if len(history_df) == 0:
            st.info("No predictions found. Make your first prediction!")
            st.stop()
        
        st.subheader(f"Total Predictions: {len(history_df)}")
        
        # Summary
        col1, col2, col3 = st.columns(3)
        positive_count = history_df['prediction_result'].sum()
        negative_count = len(history_df) - positive_count
        
        col1.metric("Positive Results", positive_count)
        col2.metric("Negative Results", negative_count)
        col3.metric("Latest Probability", f"{history_df.iloc[0]['probability_parkinsons']:.2%}")
        
        # Display history table
        st.markdown("---")
        history_df['prediction_date'] = pd.to_datetime(history_df['prediction_date'])
        history_df['Result'] = history_df['prediction_result'].map({0: '✅ Negative', 1: '⚠️ Positive'})
        history_df['Probability'] = history_df['probability_parkinsons'].apply(lambda x: f"{x:.2%}")
        
        display_df = history_df[['Result', 'Probability', 'confidence_level', 'prediction_date']]
        display_df.columns = ['Result', 'Probability', 'Confidence', 'Date']
        
        st.dataframe(display_df, use_container_width=True)
        
        # Trend chart
        st.markdown("---")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=history_df['prediction_date'],
            y=history_df['probability_parkinsons'],
            mode='lines+markers',
            name='Parkinson\'s Probability',
            line=dict(color='red', width=2)
        ))
        fig.update_layout(
            title='Probability Trend Over Time',
            xaxis_title='Date',
            yaxis_title='Probability',
            yaxis_tickformat='.0%',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif page == "💾 Database":
        st.header("Database Management")
        
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Tables", "📈 Statistics", "💾 Backup", "📋 Logs"])
        
        with tab1:
            st.subheader("Database Tables")
            
            table_option = st.selectbox("Select Table", 
                                       ["users", "predictions", "voice_measurements", 
                                        "model_metrics", "feedback", "system_logs"])
            
            if st.button("Load Table Data"):
                query = f"SELECT * FROM {table_option} ORDER BY rowid DESC LIMIT 100"
                df = pd.read_sql_query(query, db.conn)
                st.dataframe(df, use_container_width=True)
                st.info(f"Showing up to 100 most recent records from {table_option}")
                
                # Export option
                if st.button("Export to CSV"):
                    filename = f"{table_option}_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                    if db.export_to_csv(table_option, filename):
                        st.success(f"✅ Exported to {filename}")
        
        with tab2:
            st.subheader("Database Statistics")
            stats = db.get_statistics()
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("### Overview")
                st.write(f"**Total Users:** {stats['total_users']}")
                st.write(f"**Total Predictions:** {stats['total_predictions']}")
                st.write(f"**Positive Cases:** {stats['positive_cases']}")
                st.write(f"**Negative Cases:** {stats['negative_cases']}")
                st.write(f"**Average Confidence:** {stats['avg_confidence']:.2%}")
            
            with col2:
                # Database size
                if os.path.exists('parkinsons_predictions.db'):
                    db_size = os.path.getsize('parkinsons_predictions.db') / (1024 * 1024)
                    st.markdown("### Database Info")
                    st.write(f"**Database Size:** {db_size:.2f} MB")
                    st.write(f"**Database File:** parkinsons_predictions.db")
        
        with tab3:
            st.subheader("Backup & Export")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Create Backup")
                backup_name = st.text_input("Backup filename", 
                                           value=f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db")
                
                if st.button("Create Backup", use_container_width=True):
                    if db.backup_database(backup_name):
                        st.success(f"✅ Backup created: {backup_name}")
                    else:
                        st.error("❌ Backup failed")
            
            with col2:
                st.markdown("### Export All Data")
                if st.button("Export All Tables", use_container_width=True):
                    tables = ["users", "predictions", "voice_measurements", "model_metrics"]
                    for table in tables:
                        filename = f"{table}_{datetime.now().strftime('%Y%m%d')}.csv"
                        db.export_to_csv(table, filename)
                    st.success("✅ All tables exported!")
        
        with tab4:
            st.subheader("System Logs")
            
            log_limit = st.slider("Number of logs to display", 10, 200, 50)
            logs_df = db.get_recent_logs(limit=log_limit)
            
            if len(logs_df) > 0:
                # Color code by log type
                def color_log_type(val):
                    if val == 'ERROR':
                        return 'background-color: #ffcccc'
                    elif val == 'WARNING':
                        return 'background-color: #fff4cc'
                    elif val == 'INFO':
                        return 'background-color: #ccffcc'
                    return ''
                
                styled_df = logs_df.style.applymap(color_log_type, subset=['log_type'])
                st.dataframe(styled_df, use_container_width=True)
            else:
                st.info("No logs available")
    
    else:  # Info page
        st.header("About Parkinson's Disease")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 🧠 Overview
            Parkinson's Disease is a progressive nervous system disorder that affects movement. 
            It develops gradually, sometimes starting with a barely noticeable tremor in just one hand.
            
            ### 🔬 Detection Method
            This system uses voice-based detection through 22 biomedical voice measurements:
            
            **Frequency Measures:**
            - Fo, Fhi, Flo: Vocal fundamental frequency variations
            
            **Jitter Measures:**
            - Measures of variation in fundamental frequency
            - RAP, PPQ, DDP: Different jitter calculation methods
            
            **Shimmer Measures:**
            - Measures of variation in amplitude
            - APQ3, APQ5, APQ, DDA: Amplitude perturbation quotients
            
            **Noise Measures:**
            - NHR: Noise-to-Harmonics Ratio
            - HNR: Harmonics-to-Noise Ratio
            
            **Nonlinear Measures:**
            - RPDE, DFA, PPE: Complexity measures
            - D2: Correlation dimension
            - spread1, spread2: Nonlinear fundamental frequency variation
            """)
        
        with col2:
            st.markdown("""
            ### 🏥 Symptoms
            - Tremor (often begins in hands)
            - Slowed movement (bradykinesia)
            - Rigid muscles
            - Impaired posture and balance
            - Loss of automatic movements
            - Speech changes
            - Writing changes
            
            ### 📊 About This System
            
            **Technology Stack:**
            - Machine Learning: Scikit-learn
            - Database: SQLite
            - Frontend: Streamlit
            - Visualization: Plotly
            
            **Features:**
            - User account management
            - Prediction history tracking
            - Real-time analytics
            - Database management tools
            - Performance monitoring
            
            **Model Performance:**
            """)
            
            if os.path.exists('model_comparison.csv'):
                st.dataframe(pd.read_csv('model_comparison.csv'), use_container_width=True)
            
            st.markdown("""
            ### 📚 References
            - UCI Machine Learning Repository
            - Parkinson's Disease Foundation
            - National Institute of Neurological Disorders
            """)
        
        st.markdown("---")
        st.error("""
        ### ⚠️ Important Disclaimer
        
        **This system is for educational and research purposes only.**
        
        - Not intended for medical diagnosis or treatment
        - Always consult qualified healthcare professionals
        - Do not make medical decisions based solely on these predictions
        - Early detection should be confirmed by clinical diagnosis
        - Regular medical checkups are essential
        """)
    
    st.markdown("---")
    st.markdown("<p style='text-align: center; color: gray;'>Educational Use Only | Powered by AI & SQL Database</p>", 
                unsafe_allow_html=True)

if __name__ == "__main__":
    main()
