# ProcessLens 🔍

ProcessLens is a Streamlit dashboard for analyzing process cycle time and identifying bottlenecks in sequential workflows.

The app works with event logs that contain `case_id`, `stage`, and `timestamp` columns. It calculates how long each case spends in every stage, summarizes workflow performance, and highlights the slowest stage in the process.

## Live Demo

The app is deployed on Streamlit Cloud:

https://processlens-sarabaj.streamlit.app

## Overview

Many operational workflows move through repeated stages, such as support tickets, approvals, order fulfillment, or internal requests. When delays happen, it can be difficult to identify which step is causing the slowdown.

ProcessLens helps analyze this by converting timestamped process events into clear metrics and visualizations that support process improvement decisions.

## Features

- Upload a CSV event log
- Calculate duration spent in each process stage
- Identify the bottleneck stage automatically
- Show average, median, and maximum stage duration
- Display total cycle time distribution
- Provide a simple insight summary
- Include a sample generated dataset for testing

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- Streamlit Cloud

## Dataset Format

The input CSV should contain the following columns:

| Column | Description |
|---|---|
| `case_id` | Unique ID for each case, request, order, or ticket |
| `stage` | Process stage name |
| `timestamp` | Date and time when the case entered the stage |

Example:

```csv
case_id,stage,timestamp
1,Received,2026-01-01 08:00:00
1,Triaged,2026-01-01 09:00:00
1,In Progress,2026-01-01 13:00:00
1,Review,2026-01-02 09:00:00
1,Resolved,2026-01-02 16:00:00
```

## Project Structure

```text
processlens/
├── app.py
├── analysis.py
├── generate_data.py
├── requirements.txt
├── data/
│   └── process_events.csv
└── README.md
```

## How to Run Locally

Install the requirements:

```bash
pip install -r requirements.txt
```

Generate sample data:

```bash
python generate_data.py
```

Run the dashboard:

```bash
streamlit run app.py
```

The app will open locally in the browser, usually at:

```text
http://localhost:8501
```

## Deployment

This project is deployed using Streamlit Cloud.  
The deployment connects directly to the GitHub repository and runs the main Streamlit file:

```text
app.py
```

## Main Files

| File | Purpose |
|---|---|
| `app.py` | Streamlit dashboard interface |
| `analysis.py` | Core process analysis functions |
| `generate_data.py` | Generates sample event log data |
| `data/process_events.csv` | Sample dataset used by the dashboard |

## Future Improvements

- Add filtering by team, region, or process type
- Add case-level drill-down
- Detect skipped or repeated stages
- Export summary reports
- Add support for uploaded Excel files
- Add comparison between time periods

## Purpose

This project was created to practice operations analytics, process bottleneck detection, dashboard development, cloud deployment, and data visualization using Python.
