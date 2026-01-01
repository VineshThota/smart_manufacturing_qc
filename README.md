# 🏭 Smart Manufacturing Quality Control System

## IoT + AI + Physical AI Integration for Real-time Quality Monitoring

A comprehensive Python-based application that combines Internet of Things (IoT) sensors, Artificial Intelligence (AI) computer vision, and Physical AI robotics for intelligent manufacturing quality control and predictive maintenance.

## 🚀 Features

### IoT Integration
- **Real-time Sensor Monitoring**: Temperature, vibration, and pressure sensors
- **Anomaly Detection**: AI-powered sensor data analysis
- **Edge Computing**: Local data processing and decision making
- **Data Logging**: SQLite database for historical sensor data

### AI Computer Vision
- **Defect Detection**: OpenCV-based image analysis for quality inspection
- **Machine Learning**: Scikit-learn algorithms for predictive analytics
- **Real-time Processing**: Instant defect classification and confidence scoring
- **Multiple Defect Types**: Detection of scratches, dents, discoloration, cracks, and misalignment

### Physical AI Robotics
- **Automated Interventions**: Robot actions based on AI decisions
- **Corrective Actions**: Part rejection, parameter adjustment, production stopping
- **Human-Robot Collaboration**: Operator alerts and collaborative workflows
- **Status Monitoring**: Real-time robot status and action tracking

### Predictive Maintenance
- **Equipment Health Monitoring**: Continuous assessment of machinery condition
- **Failure Prediction**: Proactive maintenance scheduling
- **Cost Optimization**: Reduced downtime and maintenance costs
- **Multi-equipment Tracking**: Conveyor belts, robotic arms, vision systems, sensor arrays

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python-based web interface)
- **Backend**: Python with SQLite database
- **Computer Vision**: OpenCV for image processing
- **Machine Learning**: Scikit-learn for anomaly detection
- **Data Visualization**: Plotly for interactive charts
- **IoT Simulation**: Custom Python classes for sensor data
- **Database**: SQLite for data persistence

## 📋 Prerequisites

- Python 3.8 or higher
- pip package manager
- Web browser for Streamlit interface

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/VineshThota/new-repo.git
   cd new-repo/smart_manufacturing_qc
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Access the dashboard**:
   Open your web browser and navigate to `http://localhost:8501`

## 🎯 Usage

### Dashboard Overview
The application provides a comprehensive dashboard with four main sections:

#### 1. IoT Sensors Tab
- **Real-time Metrics**: Live temperature, vibration, and pressure readings
- **Anomaly Detection**: Automatic identification of sensor anomalies
- **Trend Analysis**: Historical sensor data visualization
- **Alert System**: Immediate notifications for abnormal conditions

#### 2. Quality Inspection Tab
- **Image Upload**: Upload product images for AI analysis
- **Defect Detection**: Automated identification of quality issues
- **Confidence Scoring**: AI confidence levels for detected defects
- **Inspection History**: Log of all quality inspections

#### 3. Robot Status Tab
- **Robot Monitoring**: Real-time status of physical AI robots
- **Action Tracking**: History of robot interventions
- **Available Actions**: List of possible robot responses
- **Intervention Logs**: Detailed records of corrective actions

#### 4. Predictive Maintenance Tab
- **Equipment Health**: Visual health status of all equipment
- **Failure Predictions**: Probability-based maintenance scheduling
- **Urgency Levels**: Color-coded priority system
- **Maintenance Recommendations**: AI-generated action plans

### System Controls
- **Auto Mode**: Continuous monitoring and data generation
- **Manual Inspection**: On-demand quality checks
- **Real-time Updates**: Live dashboard refresh every 2 seconds

## 🏗️ Architecture

### Component Structure
```
Smart Manufacturing QC System
├── IoT Sensor Simulator
│   ├── Temperature Monitoring
│   ├── Vibration Analysis
│   └── Pressure Tracking
├── AI Quality Inspector
│   ├── Computer Vision Engine
│   ├── Defect Classification
│   └── Anomaly Detection
├── Physical AI Robot
│   ├── Decision Engine
│   ├── Action Controller
│   └── Status Monitor
└── Predictive Maintenance Engine
    ├── Health Assessment
    ├── Failure Prediction
    └── Maintenance Scheduler
```

### Data Flow
1. **IoT Sensors** → Generate real-time data
2. **AI Analysis** → Process sensor and image data
3. **Decision Engine** → Determine required actions
4. **Physical AI** → Execute corrective measures
5. **Database** → Store all operational data
6. **Dashboard** → Visualize system status

## 📊 Key Metrics

- **Anomaly Rate**: Percentage of sensor readings flagged as anomalous
- **Defect Rate**: Percentage of products with detected quality issues
- **Robot Intervention Rate**: Frequency of automated corrective actions
- **Equipment Health Scores**: Real-time condition assessment
- **Maintenance Urgency Levels**: Priority-based maintenance scheduling

## 🔍 Technical Details

### IoT Sensor Simulation
- Realistic sensor data generation with noise modeling
- Configurable anomaly injection (5% probability)
- Multi-parameter monitoring (temperature, vibration, pressure)

### AI Computer Vision
- Edge detection using Canny algorithm
- Defect classification based on edge density analysis
- Confidence scoring with threshold-based decision making

### Physical AI Integration
- Rule-based decision engine for robot actions
- Multi-action capability (reject, rework, alert, stop, adjust)
- Status tracking and intervention logging

### Predictive Maintenance
- Health degradation modeling based on operational data
- Failure probability calculation using equipment health scores
- Urgency classification (HIGH, MEDIUM, LOW, NORMAL)

## 🚀 Deployment Options

### Local Development
```bash
streamlit run app.py
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Cloud Deployment
- **Streamlit Cloud**: Direct deployment from GitHub
- **Heroku**: Platform-as-a-Service deployment
- **AWS/GCP/Azure**: Container-based deployment

## 🔮 Future Enhancements

- **Real IoT Integration**: Connect to actual sensor hardware
- **Advanced ML Models**: Deep learning for defect detection
- **Robot API Integration**: Connect to real robotic systems
- **Multi-site Monitoring**: Distributed manufacturing support
- **Mobile App**: iOS/Android companion application
- **Advanced Analytics**: Machine learning insights and optimization

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Vinesh Thota**
- GitHub: [@VineshThota](https://github.com/VineshThota)
- Email: vineshthota1@gmail.com

## 🙏 Acknowledgments

- OpenCV community for computer vision tools
- Streamlit team for the amazing web framework
- Scikit-learn contributors for machine learning algorithms
- Manufacturing industry experts for domain knowledge

---

**Built with ❤️ using Python, IoT, AI, and Physical AI technologies**