# 🚔 Crime Intelligence & Predictive Analytics Platform (CIIMS)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-6-green?style=for-the-badge&logo=django)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?style=for-the-badge&logo=bootstrap)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?style=for-the-badge&logo=sqlite)
![LangChain](https://img.shields.io/badge/LangChain-AI-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-orange?style=for-the-badge)

### **AI-Powered Crime Intelligence & Predictive Analytics Platform**

*A next-generation digital policing platform that combines Artificial Intelligence, Crime Analytics, Predictive Intelligence, and GIS Mapping to assist law enforcement agencies in smarter, faster, and data-driven investigations.*

</div>

---

# 📖 Overview

Crime Intelligence & Predictive Analytics Platform (CIIMS) is an intelligent law enforcement system designed to modernize crime investigation, case management, and predictive policing. The platform centralizes crime records, suspect information, officer assignments, evidence management, analytics, and AI-powered investigation into a single web application.

Using Artificial Intelligence, officers can search crime records using natural language instead of manually navigating multiple screens. Integrated GIS mapping visualizes crime locations and hotspots, while predictive analytics identifies high-risk areas using historical crime data.

The platform aims to reduce investigation time, improve operational efficiency, and enable proactive policing through intelligent decision-making.

---

# 🎯 Problem Statement

Traditional crime management systems rely heavily on manual workflows and disconnected data sources, making investigations slower and less efficient. Officers often face challenges such as:

- Manual crime record management
- Fragmented investigation data
- Time-consuming searches
- Lack of predictive analysis
- No centralized intelligence system
- Limited visualization of crime trends
- Inefficient resource allocation

These issues reduce investigation efficiency and hinder timely decision-making.

---

# 💡 Proposed Solution

CIIMS provides an integrated digital ecosystem for law enforcement by combining:

- AI-powered Crime Investigation Assistant
- Crime Record Management
- Officer Management
- Suspect Tracking
- Evidence Management
- Interactive GIS Mapping
- Crime Hotspot Detection
- Predictive Crime Analytics
- Dashboard & Reports

The AI assistant allows investigators to retrieve information using natural language while synchronizing results with an interactive India map for better situational awareness.

---

# ✨ Key Features

## 🚔 Crime Management

- Add, Update, Delete Crime Records
- Advanced Crime Search
- Crime Status Tracking
- Crime Severity Classification
- Crime Timeline
- Case History

---

## 👮 Officer Management

- Officer Profiles
- Assigned Investigations
- Performance Dashboard
- Case Monitoring

---

## 🕵️ Suspect Management

- Suspect Database
- Criminal History
- Linked Crime Records
- Investigation Status

---

## 📂 Evidence Management

- Digital Evidence Storage
- Case Attachments
- Investigation Timeline
- Evidence Linking

---

## 🤖 AI Crime Investigation Assistant

Built using:

- LangChain
- LangGraph
- Ollama
- Qwen 2.5 LLM

Features:

- Natural Language Search
- Crime Lookup
- Suspect Search
- Officer Search
- Evidence Search
- AI Investigation Summary
- Intelligent Recommendations
- Context-Aware Responses
- Map Synchronization

Example Queries:

```text
Show robbery cases in Bengaluru

Find cybercrime cases reported this month

Locate crime CR105

Show crimes assigned to Officer Rahul

Find suspects involved in robbery

Generate today's investigation report

Show high-risk crime hotspots
```

---

# 🗺️ GIS Crime Mapping

Interactive India Map provides:

- Crime Markers
- Auto Zoom
- Marker Clustering
- Crime Heatmaps
- Hotspot Visualization
- Area Filtering
- Popup Information
- Severity-Based Colors

---

# 📊 Analytics Dashboard

Dashboard includes:

- Total Crimes
- Solved Cases
- Pending Cases
- Active Investigations
- Monthly Crime Trends
- Crime Type Distribution
- District Comparison
- Severity Analysis
- Officer Performance
- Recent Activities

---

# 🔮 Predictive Analytics

The prediction engine analyzes historical crime data to identify:

- High Risk Areas
- Crime Hotspots
- Future Crime Probability
- Crime Trend Forecasting
- Risk Scores
- Pattern Analysis

This enables proactive policing and better resource allocation.

---

# 🏗️ System Architecture

```
                              User
                                │
                                ▼
                     Bootstrap Web Dashboard
                                │
                                ▼
                        Django Backend
                                │
       ┌────────────────────────┼─────────────────────────┐
       │                        │                         │
       ▼                        ▼                         ▼
 Crime Management      AI Investigation Agent      Prediction Engine
       │                        │                         │
       ▼                        ▼                         ▼
 SQLite Database       LangChain + LangGraph       Analytics Module
       │                        │                         │
       └────────────────────────┼─────────────────────────┘
                                ▼
                     Interactive India GIS Map
```

---

# ⚙️ Technology Stack

## Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Chart.js
- Leaflet.js

---

## Backend

- Django
- Django REST Framework
- Python 3.11

---

## Artificial Intelligence

- LangChain
- LangGraph
- Ollama
- Qwen 2.5 LLM

---

## Database

- SQLite

Future Support:

- PostgreSQL

---

## GIS & Visualization

- Leaflet
- OpenStreetMap
- Chart.js

---

# 📂 Project Structure

```
Crime_Intelligence_Platform/

│
├── crime_ai_agent/
│   ├── prompts.py
│   ├── graph.py
│   ├── tools.py
│   └── app.py
│
├── crime_intelligence/
│
├── crimes/
│
├── prediction/
│
├── templates/
│
├── static/
│
├── media/
│
├── db.sqlite3
│
├── manage.py
│
├── requirements.txt
│
└── README.md
```

---

# 🚀 Installation Guide

## Clone Repository

```bash
git clone https://github.com/yourusername/crime-intelligence-platform.git

cd crime-intelligence-platform
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
py -m pip install -r requirements.txt
```

---

## Create Environment File

Create a `.env` file:

```env
SECRET_KEY=your_secret_key

DEBUG=True

DATABASE_ENGINE=django.db.backends.sqlite3

DATABASE_NAME=db.sqlite3

OLLAMA_BASE_URL=http://localhost:11434

OLLAMA_MODEL=qwen2.5:7b

LANGCHAIN_TRACING_V2=false

LANGCHAIN_API_KEY=

TIME_ZONE=Asia/Kolkata
```

---

## Run Migrations

```bash
python manage.py migrate
```

---

## Create Admin User

```bash
python manage.py createsuperuser
```

---

## Start Development Server

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/
```

---

# 🔐 Security Features

- Django Authentication
- Role-Based Access Control
- CSRF Protection
- Secure Password Validation
- Session Security
- WhiteNoise Static File Security

---

# 🌍 Future Enhancements

- Facial Recognition
- Vehicle Detection
- CCTV Analytics
- Voice-Based AI Assistant
- Mobile Application
- Multi-State Crime Database
- Real-Time Crime Alerts
- Blockchain Evidence Storage
- Predictive Patrol Routing
- Multi-Language AI Support
- Cloud Deployment

---

# 🎯 Project Impact

The platform aims to:

- Improve investigation efficiency
- Reduce manual effort
- Enable AI-assisted policing
- Detect crime hotspots
- Support data-driven decision-making
- Enhance officer productivity
- Improve public safety
- Promote proactive crime prevention

---

# 👥 Team Contributions

This project was collaboratively developed as a hackathon solution focusing on:

- Artificial Intelligence
- Machine Learning Integration
- Backend Development
- Frontend Development
- Database Design
- GIS Visualization
- Predictive Analytics
- User Experience Design

---

# 📜 License

This project is licensed under the **MIT License**.

---

# 🙏 Acknowledgements

We would like to thank the open-source community and the developers of:

- Django
- Django REST Framework
- LangChain
- LangGraph
- Ollama
- Qwen
- Bootstrap
- Leaflet
- Chart.js
- OpenStreetMap
- Python Community

---

<div align="center">

## 🚔 Crime Intelligence & Predictive Analytics Platform (CIIMS)

### **Building Smarter Policing Through Artificial Intelligence, Predictive Analytics & Geospatial Intelligence**

⭐ If you found this project interesting, please consider giving it a **Star** on GitHub.

Made with ❤️ for Smart Law Enforcement.

</div>
