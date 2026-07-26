# AI Powered SOC Monitoring Dashboard

## Project Overview

AI Powered Security Operations Center (SOC) Monitoring Dashboard is a cybersecurity-based web application designed to monitor, analyze, and manage security threats efficiently.

The system allows users to upload security logs, analyze suspicious activities, detect potential threats, generate security incidents, and create security reports. It provides a centralized dashboard for security monitoring and incident response.

This project combines Artificial Intelligence concepts, data analysis, and visualization techniques to support Security Operations Center activities.

---

## Features

### User Authentication
- User registration and login system
- Demo login functionality
- Session-based user management

### Security Log Monitoring
- Upload security log files in CSV format
- Analyze security events
- Display uploaded log information

### AI-Based Threat Analysis
- Analyze security events automatically
- Identify potential threats
- Classify threats based on severity levels
- Generate security recommendations

### SOC Dashboard
- Centralized security monitoring dashboard
- Displays:
  - Total security alerts
  - Critical alerts
  - High severity alerts
  - Medium severity alerts
  - Low severity alerts
- Security alert visualization using charts

### Incident Management
- Store detected security incidents
- View incident details
- Track threat status
- Manage security recommendations

### Security Report Generation
- Generate PDF security reports
- Export incident information
- Maintain security analysis records

---

# Technologies Used

## Frontend
- HTML5
- CSS3
- Bootstrap

## Backend
- Python
- Flask Framework

## Database
- SQLite
- Flask SQLAlchemy

## Data Analysis
- Pandas
- Matplotlib

## Report Generation
- ReportLab

---

# System Workflow

```
User Login/Register
        |
        |
SOC Dashboard
        |
        |
Upload Security Logs
        |
        |
AI Threat Analysis
        |
        |
Incident Detection
        |
        |
Report Generation
```

---

# Project Structure

```
AI-SOC-Monitoring-Dashboard

│
├── app.py
├── config.py
├── database.py
├── models.py
│
├── uploads/
│
├── static/
│   ├── css/
│   │    └── style.css
│   │
│   └── charts/
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── upload_logs.html
│   ├── ai_analysis.html
│   └── incidents.html
│
└── README.md
```

---

# Installation and Setup

## Step 1: Clone Repository

```
git clone https://github.com/your-username/AI-SOC-Monitoring-Dashboard.git
```

## Step 2: Open Project Folder

```
cd AI-SOC-Monitoring-Dashboard
```

## Step 3: Create Virtual Environment

```
python -m venv venv
```

## Step 4: Activate Virtual Environment

Windows:

```
venv\Scripts\activate
```

Linux/Mac:

```
source venv/bin/activate
```

## Step 5: Install Required Packages

```
pip install flask flask_sqlalchemy pandas matplotlib reportlab
```

## Step 6: Run Application

```
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

# Demo Credentials

```
Email:
demo@soc.com

Password:
Demo@123
```

---

# Sample CSV Log Format

Example:

```csv
Event,Severity
Failed Login Attempt,High
Malware Detection,Critical
Port Scan,Medium
Normal Activity,Low
```

---

# Objectives

- Develop an AI-based cybersecurity monitoring platform
- Detect suspicious security activities
- Analyze security logs automatically
- Generate incident reports
- Improve security incident response
- Provide SOC analysts with centralized monitoring

---

# Future Enhancements

- Real-time security log monitoring
- Machine Learning threat prediction
- IP reputation checking
- Email security alerts
- Role-based user access
- SIEM platform integration
- Real-time attack visualization

---

# Conclusion

AI Powered SOC Monitoring Dashboard provides an intelligent solution for cybersecurity monitoring by combining Artificial Intelligence, data analysis, visualization, and web technologies.

The system helps security teams detect threats, analyze incidents, and generate reports efficiently through a centralized SOC dashboard.

---

# Author

**Lohitha Nemallapudi**

**Domain:** Cybersecurity and Artificial Intelligence

**Project Type:** Major Project