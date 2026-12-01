
# ♻️ Smart Waste Collection Routing System

## Project Overview

The Smart Waste Collection Routing System is a software-based environmental solution designed to improve garbage collection efficiency using simulated IoT sensor readings, data analytics and route optimization.

The system monitors dustbin fill levels, identifies bins requiring collection and generates an optimized collection sequence.

## Features

- Simulated IoT dustbin monitoring
- Real-time-style waste level dashboard
- Dustbin status classification
- Automated collection alerts
- Nearest Neighbour route optimization
- Interactive Bengaluru waste monitoring map
- Environmental impact analysis
- Collection history tracking
- Downloadable CSV reports

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Folium
- Streamlit-Folium
- GIS
- Simulated IoT sensor data

## System Workflow

Input → Processing → Output

**Input:** Simulated dustbin fill levels, geographical coordinates and vehicle depot location.

**Processing:** Waste analysis, collection prioritization and route optimization.

**Output:** Monitoring dashboard, collection alerts, optimized route map and environmental impact estimates.

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install the dependencies.

```bash
pip install -r requirements.txt
```

4. Run the application.

```bash
streamlit run app.py
```

## Important Note

This is a software-based prototype. IoT sensor readings are simulated using Python. No physical hardware is required.

Route distances and environmental impact values are illustrative estimates based on the assumptions documented in the application.
