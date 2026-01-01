import streamlit as st
import pandas as pd
import numpy as np
import cv2
import json
import time
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import sqlite3
import threading
import queue
from PIL import Image
import io
import base64

# Initialize database
def init_database():
    conn = sqlite3.connect('manufacturing_data.db', check_same_thread=False)
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME,
            temperature REAL,
            vibration REAL,
            pressure REAL,
            anomaly_score REAL,
            status TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quality_inspections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME,
            defect_detected BOOLEAN,
            defect_type TEXT,
            confidence_score REAL,
            action_taken TEXT,
            robot_intervention BOOLEAN
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS maintenance_predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME,
            equipment_id TEXT,
            failure_probability REAL,
            recommended_action TEXT,
            urgency_level TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

class IoTSensorSimulator:
    def __init__(self):
        self.base_temp = 75.0
        self.base_vibration = 0.5
        self.base_pressure = 14.7
        self.anomaly_factor = 1.0
        
    def generate_sensor_data(self):
        # Simulate realistic sensor readings with occasional anomalies
        temp_noise = np.random.normal(0, 2)
        vib_noise = np.random.normal(0, 0.1)
        press_noise = np.random.normal(0, 0.5)
        
        # Introduce anomalies 5% of the time
        if np.random.random() < 0.05:
            self.anomaly_factor = np.random.uniform(1.5, 3.0)
        else:
            self.anomaly_factor = 1.0
            
        temperature = self.base_temp + temp_noise * self.anomaly_factor
        vibration = self.base_vibration + vib_noise * self.anomaly_factor
        pressure = self.base_pressure + press_noise * self.anomaly_factor
        
        return {
            'timestamp': datetime.now(),
            'temperature': temperature,
            'vibration': vibration,
            'pressure': pressure
        }

class AIQualityInspector:
    def __init__(self):
        self.defect_types = ['scratch', 'dent', 'discoloration', 'crack', 'misalignment']
        self.scaler = StandardScaler()
        self.anomaly_detector = IsolationForest(contamination=0.1, random_state=42)
        
    def detect_defects_from_image(self, image_array):
        # Simulate computer vision defect detection
        # In real implementation, this would use trained CNN models
        
        # Convert to grayscale for analysis
        gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
        
        # Apply edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Count edge pixels as a simple defect indicator
        edge_density = np.sum(edges > 0) / edges.size
        
        # Simulate defect detection based on edge density
        defect_threshold = 0.15
        defect_detected = edge_density > defect_threshold
        
        if defect_detected:
            defect_type = np.random.choice(self.defect_types)
            confidence = min(0.95, edge_density * 5)
        else:
            defect_type = None
            confidence = 1 - edge_density * 3
            
        return {
            'defect_detected': defect_detected,
            'defect_type': defect_type,
            'confidence_score': confidence,
            'edge_density': edge_density
        }
    
    def analyze_sensor_anomaly(self, sensor_data):
        # Prepare data for anomaly detection
        features = np.array([[sensor_data['temperature'], 
                            sensor_data['vibration'], 
                            sensor_data['pressure']]])
        
        # Predict anomaly (in real scenario, model would be pre-trained)
        try:
            anomaly_score = self.anomaly_detector.decision_function(features)[0]
            is_anomaly = self.anomaly_detector.predict(features)[0] == -1
        except:
            # If not enough data for prediction, use simple thresholds
            temp_anomaly = abs(sensor_data['temperature'] - 75) > 10
            vib_anomaly = sensor_data['vibration'] > 1.0
            press_anomaly = abs(sensor_data['pressure'] - 14.7) > 3
            
            is_anomaly = temp_anomaly or vib_anomaly or press_anomaly
            anomaly_score = -0.5 if is_anomaly else 0.5
            
        return {
            'anomaly_score': anomaly_score,
            'is_anomaly': is_anomaly
        }

class PhysicalAIRobot:
    def __init__(self):
        self.robot_status = 'idle'
        self.available_actions = [
            'reject_part',
            'adjust_parameters',
            'alert_operator',
            'stop_production',
            'rework_part'
        ]
        
    def take_corrective_action(self, defect_info, sensor_anomaly):
        # Simulate physical AI robot intervention
        actions_taken = []
        
        if defect_info['defect_detected']:
            if defect_info['confidence_score'] > 0.8:
                actions_taken.append('reject_part')
                if defect_info['defect_type'] in ['crack', 'misalignment']:
                    actions_taken.append('stop_production')
            else:
                actions_taken.append('rework_part')
                
        if sensor_anomaly['is_anomaly']:
            actions_taken.append('adjust_parameters')
            if sensor_anomaly['anomaly_score'] < -0.8:
                actions_taken.append('alert_operator')
                
        self.robot_status = 'active' if actions_taken else 'idle'
        
        return {
            'actions_taken': actions_taken,
            'robot_status': self.robot_status,
            'intervention_required': len(actions_taken) > 0
        }

class PredictiveMaintenanceEngine:
    def __init__(self):
        self.equipment_health = {
            'conveyor_belt': 0.95,
            'robotic_arm': 0.88,
            'vision_system': 0.92,
            'sensor_array': 0.90
        }
        
    def predict_maintenance_needs(self, sensor_data, quality_data):
        predictions = []
        
        for equipment, health in self.equipment_health.items():
            # Simulate health degradation based on usage and anomalies
            degradation = 0.001  # Base degradation
            
            if sensor_data.get('is_anomaly', False):
                degradation += 0.01
                
            if quality_data.get('defect_detected', False):
                degradation += 0.005
                
            # Update health
            self.equipment_health[equipment] = max(0, health - degradation)
            
            # Calculate failure probability
            failure_prob = 1 - self.equipment_health[equipment]
            
            # Determine urgency
            if failure_prob > 0.3:
                urgency = 'HIGH'
                action = 'Schedule immediate maintenance'
            elif failure_prob > 0.15:
                urgency = 'MEDIUM'
                action = 'Schedule maintenance within 48 hours'
            elif failure_prob > 0.05:
                urgency = 'LOW'
                action = 'Monitor closely, schedule routine maintenance'
            else:
                urgency = 'NORMAL'
                action = 'Continue normal operation'
                
            predictions.append({
                'equipment_id': equipment,
                'failure_probability': failure_prob,
                'recommended_action': action,
                'urgency_level': urgency,
                'health_score': self.equipment_health[equipment]
            })
            
        return predictions

# Initialize components
if 'sensor_sim' not in st.session_state:
    st.session_state.sensor_sim = IoTSensorSimulator()
    st.session_state.ai_inspector = AIQualityInspector()
    st.session_state.robot = PhysicalAIRobot()
    st.session_state.maintenance_engine = PredictiveMaintenanceEngine()
    st.session_state.data_queue = queue.Queue()
    init_database()

def save_sensor_data(data, anomaly_info):
    conn = sqlite3.connect('manufacturing_data.db', check_same_thread=False)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO sensor_data (timestamp, temperature, vibration, pressure, anomaly_score, status)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        data['timestamp'],
        data['temperature'],
        data['vibration'],
        data['pressure'],
        anomaly_info['anomaly_score'],
        'anomaly' if anomaly_info['is_anomaly'] else 'normal'
    ))
    
    conn.commit()
    conn.close()

def save_quality_data(quality_info, robot_action):
    conn = sqlite3.connect('manufacturing_data.db', check_same_thread=False)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO quality_inspections (timestamp, defect_detected, defect_type, confidence_score, action_taken, robot_intervention)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        datetime.now(),
        quality_info['defect_detected'],
        quality_info['defect_type'],
        quality_info['confidence_score'],
        ', '.join(robot_action['actions_taken']) if robot_action['actions_taken'] else 'none',
        robot_action['intervention_required']
    ))
    
    conn.commit()
    conn.close()

def get_recent_data(table_name, limit=100):
    conn = sqlite3.connect('manufacturing_data.db', check_same_thread=False)
    df = pd.read_sql_query(f'SELECT * FROM {table_name} ORDER BY timestamp DESC LIMIT {limit}', conn)
    conn.close()
    return df

# Streamlit App
st.set_page_config(
    page_title="Smart Manufacturing Quality Control",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 Smart Manufacturing Quality Control System")
st.markdown("**IoT + AI + Physical AI Integration for Real-time Quality Monitoring**")

# Sidebar controls
st.sidebar.header("System Controls")
auto_mode = st.sidebar.checkbox("Auto Mode", value=True)
if st.sidebar.button("Manual Inspection"):
    st.session_state.manual_trigger = True

# Main dashboard layout
col1, col2 = st.columns([2, 1])

with col1:
    st.header("Real-time Monitoring Dashboard")
    
    # Create tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["IoT Sensors", "Quality Inspection", "Robot Status", "Predictive Maintenance"])
    
    with tab1:
        st.subheader("IoT Sensor Data")
        
        if auto_mode:
            # Generate real-time sensor data
            sensor_data = st.session_state.sensor_sim.generate_sensor_data()
            anomaly_info = st.session_state.ai_inspector.analyze_sensor_anomaly(sensor_data)
            
            # Save data
            save_sensor_data(sensor_data, anomaly_info)
            
            # Display current readings
            metric_col1, metric_col2, metric_col3 = st.columns(3)
            
            with metric_col1:
                st.metric(
                    "Temperature (°F)", 
                    f"{sensor_data['temperature']:.1f}",
                    delta=f"{sensor_data['temperature'] - 75:.1f}"
                )
                
            with metric_col2:
                st.metric(
                    "Vibration (g)", 
                    f"{sensor_data['vibration']:.2f}",
                    delta=f"{sensor_data['vibration'] - 0.5:.2f}"
                )
                
            with metric_col3:
                st.metric(
                    "Pressure (psi)", 
                    f"{sensor_data['pressure']:.1f}",
                    delta=f"{sensor_data['pressure'] - 14.7:.1f}"
                )
            
            # Anomaly status
            if anomaly_info['is_anomaly']:
                st.error(f"⚠️ ANOMALY DETECTED - Score: {anomaly_info['anomaly_score']:.3f}")
            else:
                st.success(f"✅ Normal Operation - Score: {anomaly_info['anomaly_score']:.3f}")
            
            # Plot sensor trends
            recent_sensor_data = get_recent_data('sensor_data', 50)
            if not recent_sensor_data.empty:
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=recent_sensor_data['timestamp'], y=recent_sensor_data['temperature'], name='Temperature'))
                fig.add_trace(go.Scatter(x=recent_sensor_data['timestamp'], y=recent_sensor_data['vibration']*50, name='Vibration (x50)'))
                fig.add_trace(go.Scatter(x=recent_sensor_data['timestamp'], y=recent_sensor_data['pressure'], name='Pressure'))
                fig.update_layout(title='Sensor Trends', xaxis_title='Time', yaxis_title='Values')
                st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("AI Quality Inspection")
        
        # Image upload for quality inspection
        uploaded_file = st.file_uploader("Upload product image for inspection", type=['jpg', 'jpeg', 'png'])
        
        if uploaded_file is not None:
            # Process uploaded image
            image = Image.open(uploaded_file)
            image_array = np.array(image)
            
            # Display image
            st.image(image, caption="Product Image", width=300)
            
            # Run AI inspection
            quality_result = st.session_state.ai_inspector.detect_defects_from_image(image_array)
            
            # Robot action based on quality result
            robot_action = st.session_state.robot.take_corrective_action(quality_result, anomaly_info if 'anomaly_info' in locals() else {'is_anomaly': False})
            
            # Save quality data
            save_quality_data(quality_result, robot_action)
            
            # Display results
            if quality_result['defect_detected']:
                st.error(f"🔍 DEFECT DETECTED: {quality_result['defect_type']}")
                st.error(f"Confidence: {quality_result['confidence_score']:.2%}")
            else:
                st.success("✅ No defects detected")
                st.success(f"Quality Score: {quality_result['confidence_score']:.2%}")
        
        # Display recent quality inspections
        recent_quality = get_recent_data('quality_inspections', 20)
        if not recent_quality.empty:
            st.subheader("Recent Inspections")
            st.dataframe(recent_quality[['timestamp', 'defect_detected', 'defect_type', 'confidence_score', 'action_taken']])
    
    with tab3:
        st.subheader("Physical AI Robot Status")
        
        # Robot status display
        status_col1, status_col2 = st.columns(2)
        
        with status_col1:
            if st.session_state.robot.robot_status == 'active':
                st.error(f"🤖 Robot Status: {st.session_state.robot.robot_status.upper()}")
            else:
                st.success(f"🤖 Robot Status: {st.session_state.robot.robot_status.upper()}")
        
        with status_col2:
            st.info(f"Available Actions: {len(st.session_state.robot.available_actions)}")
        
        # Display available robot actions
        st.subheader("Available Robot Actions")
        for action in st.session_state.robot.available_actions:
            st.write(f"• {action.replace('_', ' ').title()}")
        
        # Recent robot interventions
        recent_interventions = get_recent_data('quality_inspections', 10)
        if not recent_interventions.empty:
            interventions = recent_interventions[recent_interventions['robot_intervention'] == True]
            if not interventions.empty:
                st.subheader("Recent Robot Interventions")
                st.dataframe(interventions[['timestamp', 'action_taken', 'defect_type']])
    
    with tab4:
        st.subheader("Predictive Maintenance")
        
        if auto_mode and 'sensor_data' in locals():
            # Generate maintenance predictions
            maintenance_predictions = st.session_state.maintenance_engine.predict_maintenance_needs(
                {'is_anomaly': anomaly_info['is_anomaly']},
                {'defect_detected': False}
            )
            
            # Display equipment health
            st.subheader("Equipment Health Status")
            
            for pred in maintenance_predictions:
                col_eq1, col_eq2, col_eq3 = st.columns([2, 1, 1])
                
                with col_eq1:
                    st.write(f"**{pred['equipment_id'].replace('_', ' ').title()}**")
                    
                with col_eq2:
                    health_color = 'green' if pred['health_score'] > 0.8 else 'orange' if pred['health_score'] > 0.6 else 'red'
                    st.markdown(f"<span style='color: {health_color}'>Health: {pred['health_score']:.1%}</span>", unsafe_allow_html=True)
                    
                with col_eq3:
                    urgency_color = {'HIGH': 'red', 'MEDIUM': 'orange', 'LOW': 'yellow', 'NORMAL': 'green'}[pred['urgency_level']]
                    st.markdown(f"<span style='color: {urgency_color}'>{pred['urgency_level']}</span>", unsafe_allow_html=True)
                
                st.write(f"Recommended: {pred['recommended_action']}")
                st.write("---")

with col2:
    st.header("System Statistics")
    
    # Overall system metrics
    recent_sensor = get_recent_data('sensor_data', 100)
    recent_quality = get_recent_data('quality_inspections', 100)
    
    if not recent_sensor.empty:
        anomaly_rate = (recent_sensor['status'] == 'anomaly').mean()
        st.metric("Anomaly Rate", f"{anomaly_rate:.1%}")
    
    if not recent_quality.empty:
        defect_rate = recent_quality['defect_detected'].mean()
        st.metric("Defect Rate", f"{defect_rate:.1%}")
        
        intervention_rate = recent_quality['robot_intervention'].mean()
        st.metric("Robot Intervention Rate", f"{intervention_rate:.1%}")
    
    # System alerts
    st.subheader("System Alerts")
    
    if 'anomaly_info' in locals() and anomaly_info['is_anomaly']:
        st.error("🚨 Sensor anomaly detected")
    
    if 'quality_result' in locals() and quality_result['defect_detected']:
        st.error("🚨 Quality defect detected")
    
    if 'robot_action' in locals() and robot_action['intervention_required']:
        st.warning("🤖 Robot intervention in progress")
    
    # Equipment status summary
    st.subheader("Equipment Status")
    for equipment, health in st.session_state.maintenance_engine.equipment_health.items():
        status_color = 'green' if health > 0.8 else 'orange' if health > 0.6 else 'red'
        st.markdown(f"**{equipment.replace('_', ' ').title()}**: <span style='color: {status_color}'>{health:.1%}</span>", unsafe_allow_html=True)

# Auto-refresh in auto mode
if auto_mode:
    time.sleep(2)
    st.rerun()

# Footer
st.markdown("---")
st.markdown("**Smart Manufacturing QC System** - Integrating IoT Sensors + AI Computer Vision + Physical Robotics")
st.markdown("Built with Python, Streamlit, OpenCV, and scikit-learn")