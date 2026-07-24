# Open5GS Analytics Dashboard

A Python-based analytics and visualization tool for monitoring Open5GS AMF logs. The project parses AMF log files, extracts key network metrics, stores them in a SQLite database, and presents analytics through an interactive Streamlit dashboard.

## Table of Contents

- Overview
- Features
- System Architecture
- Dashboard Preview
- Technology Stack
- Project Structure
- Installation
- Usage
- Validation
- Future Improvements
- License

---

## Overview

Modern 5G core networks generate large volumes of operational logs that are difficult to analyze manually. This project provides a lightweight analytics pipeline that transforms Open5GS AMF logs into meaningful visual insights.

The workflow consists of:

1. Reading Open5GS AMF logs.
2. Parsing relevant network events.
3. Extracting analytics such as:
   - Active gNBs
   - Active AMF UEs
   - HTTP 404 errors
4. Storing processed metrics in SQLite.
5. Visualizing the results using a Streamlit dashboard.

The project was validated using Open5GS 2.8.0, UERANSIM v3.3.0, and Ubuntu 26.04 LTS.

---

## Features

- Parse Open5GS AMF (`amf.log`) log files.
- Extract key network metrics from log events.
- Monitor active gNB connections.
- Track active AMF User Equipments (UEs).
- Detect and visualize HTTP 404 errors.
- Store processed analytics in a SQLite database.
- Display network insights through an interactive Streamlit dashboard.
- Modular pipeline architecture for easy extension and maintenance.

---

## System Architecture

The following diagram illustrates the workflow of the analytics pipeline.

<p align="center">
  <img src="images/architecture.png" alt="System Architecture" width="900">
</p>

---

## Dashboard Preview

The Streamlit dashboard provides an interactive view of processed Open5GS analytics.

<p align="center">
  <img src="images/dashboard.png" alt="Dashboard Preview" width="900">
</p>

---

## Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python 3 |
| 5G Core | Open5GS 2.8.0 |
| RAN Simulator | UERANSIM v3.3.0 |
| Database | SQLite |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Operating System | Ubuntu 26.04 LTS |

---

## Project Structure

```text
Open5GS-Analytics/
├── data/                  # Input data and supporting files
├── images/                # Architecture diagram and dashboard screenshots
├── logs/                  # Open5GS log files
├── src/
│   ├── analyzer.py        # Extracts network analytics
│   ├── dashboard.py       # Streamlit dashboard
│   ├── database.py        # SQLite database operations
│   ├── main.py            # Main application entry point
│   ├── parser.py          # Parses AMF log entries
│   ├── pipeline.py        # Analytics processing pipeline
│   └── reader.py          # Reads Open5GS log files
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

---

## Installation

### Prerequisites

Before running the project, ensure the following are installed:

- Python 3.x
- Open5GS 2.8.0
- UERANSIM v3.3.0
- SQLite
- Streamlit
- Plotly

### Clone the Repository

```bash
git clone https://github.com/divineconfetti/Open5GS-Analytics.git
cd Open5GS-Analytics
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Step 1: Place the Open5GS AMF log file

Copy the `amf.log` file into the `logs/` directory.

### Step 2: Process the log file

Run the analytics pipeline:

```bash
python src/main.py
```

This parses the AMF logs, extracts network metrics, and automatically creates the SQLite database (`analytics.db`) if it does not already exist.

### Step 3: Launch the dashboard

```bash
streamlit run src/dashboard.py
```

Open the URL displayed in the terminal (typically `http://localhost:8501`) to view the dashboard.

---

## Validation

The project was developed and tested using the following environment:

| Component | Version |
|----------|---------|
| Operating System | Ubuntu 26.04 LTS |
| Open5GS | 2.8.0 |
| UERANSIM | 3.3.0 |
| Python | 3.x |
| Database | SQLite |
| Dashboard Framework | Streamlit |

The analytics pipeline was validated using Open5GS AMF (`amf.log`) log files generated during successful UE registration and network operation with UERANSIM.

---

## Future Improvements

- Support analytics for additional Open5GS components (SMF, UPF, NRF, etc.).
- Add configurable filtering for different log levels and time ranges.
- Implement advanced network performance metrics.
- Export analytics reports in CSV and PDF formats.
- Add real-time log monitoring for live dashboard updates.
- Enhance dashboard visualizations with additional interactive charts.

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.