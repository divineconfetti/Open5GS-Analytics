# Open5GS Analytics Dashboard

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Open5GS](https://img.shields.io/badge/Open5GS-2.8-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Plotly](https://img.shields.io/badge/Plotly-Interactive-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

A real-time analytics dashboard for **Open5GS** that transforms raw **AMF log data** into meaningful network insights.

Built using **Python**, **SQLite**, **Streamlit**, and **Plotly**, the application continuously parses Open5GS AMF logs, extracts important network metrics, stores analytics in a database, and visualizes them through an interactive dashboard.

The project was validated using a live **Open5GS 2.8.0 + UERANSIM** environment running on **Ubuntu 26.04 LTS**, demonstrating a complete analytics pipeline from network event generation to visualization.

---

# Dashboard Preview

> *(Add screenshots here later)*

![Dashboard](images/dashboard.png)

---

# Why this Project?

Open5GS produces detailed AMF log files containing valuable information about the state of a 5G Core network. However, manually inspecting these logs becomes increasingly difficult as the network grows.

This project automates that process by converting raw log files into structured analytics and presenting them through an intuitive dashboard, allowing users to monitor network activity in real time.

---

# Features

### 📊 Real-Time Monitoring

- Interactive Streamlit dashboard
- Automatic refresh every 5 seconds
- Live KPI cards

### 📄 Log Processing

- Parses Open5GS AMF logs
- Extracts useful network events
- Modular parsing architecture

### 📈 Network Analytics

- Active AMF Sessions
- Connected gNBs
- Active UEs
- HTTP Error Statistics
- Historical analytics trends

### 💾 Data Storage

- SQLite database
- Historical analytics snapshots
- Fast retrieval of previous metrics

### 📉 Interactive Visualization

- Plotly charts
- Historical trend analysis
- Clean dashboard interface

### 🛠 Engineering

- Modular Python project
- Easily extensible architecture
- Tested on a live Open5GS deployment

---

# Tech Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python 3 |
| 5G Core | Open5GS 2.8.0 |
| RAN Simulator | UERANSIM |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Database | SQLite |
| Operating System | Ubuntu 26.04 LTS |
| Version Control | Git & GitHub |

---

# System Architecture

```
          UERANSIM
      ┌──────────────┐
      │   UE + gNB   │
      └──────┬───────┘
             │
             ▼
      ┌──────────────┐
      │   Open5GS    │
      │     AMF      │
      └──────┬───────┘
             │
        amf.log File
             │
             ▼
      ┌──────────────┐
      │    Reader    │
      └──────┬───────┘
             ▼
      ┌──────────────┐
      │    Parser    │
      └──────┬───────┘
             ▼
      ┌──────────────┐
      │   Analyzer   │
      └──────┬───────┘
             ▼
      ┌──────────────┐
      │   SQLite DB  │
      └──────┬───────┘
             ▼
      ┌──────────────┐
      │  Dashboard   │
      │ (Streamlit)  │
      └──────────────┘
```

---

# Project Structure

```text
Open5GS-Analytics/
│
├── src/
│   ├── analyzer.py
│   ├── dashboard.py
│   ├── database.py
│   ├── main.py
│   ├── parser.py
│   ├── pipeline.py
│   └── reader.py
│
├── analytics.db
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/divineconfetti/Open5GS-Analytics.git
cd Open5GS-Analytics
```

## Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Usage

### Start the Analytics Pipeline

```bash
sudo .venv/bin/python src/main.py
```

### Launch the Dashboard

```bash
cd src
streamlit run dashboard.py
```

Visit:

```
http://localhost:8501
```

---

# Workflow

```
UERANSIM
      │
      ▼
Open5GS
      │
      ▼
AMF Log (amf.log)
      │
      ▼
Reader
      │
      ▼
Parser
      │
      ▼
Analyzer
      │
      ▼
SQLite Database
      │
      ▼
Streamlit Dashboard
```

---

# Future Improvements

- Support additional Open5GS components (SMF, NRF, UPF)
- Incremental log processing
- CSV/PDF report export
- Docker support
- Advanced dashboard filtering
- Multi-instance Open5GS monitoring

---


# Author

**Harshvardhan Baghel**

GitHub: https://github.com/divineconfetti

LinkedIn: *(Add your LinkedIn profile here.)*