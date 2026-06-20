# API Data Integration Pipeline

## Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Python and Google Cloud Platform (GCP).

The pipeline extracts cricket match data from a REST API in JSON format, transforms semi-structured data into structured datasets using Pandas, and loads the processed data into Google BigQuery for analytical querying using SQL.

The project was developed to gain hands-on experience with API integration, data transformation, cloud data warehousing, and modern data engineering practices.

---

# Business Objective

Organizations often receive data from external systems through APIs. This data is usually delivered in JSON format and contains nested structures that are difficult to analyze directly.

The objective of this project is to:

- Extract data from an external REST API
- Process and clean semi-structured JSON data
- Convert data into analytics-ready datasets
- Load processed data into a cloud data warehouse
- Perform SQL-based analysis

---

# What is ETL?

ETL stands for:

## Extract

Data is collected from an external source.

In this project:

- Source: Cricbuzz REST API
- Format: JSON

## Transform

Raw JSON data is cleaned and converted into structured tabular datasets.

Transformations performed:

- JSON exploration
- Data normalization
- Column extraction
- DataFrame creation
- CSV generation

## Load

Structured datasets are loaded into Google BigQuery for analytics.

---

# Project Architecture

```text
REST API
    ↓
JSON Response
    ↓
Python Extraction Layer
    ↓
Raw Data Storage
    ↓
Pandas Transformation Layer
    ↓
Processed CSV Files
    ↓
Google BigQuery
    ↓
SQL Analytics
```

---

# Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | ETL development |
| Requests | API communication |
| JSON | Data exchange format |
| Pandas | Data transformation |
| CSV | Structured data storage |
| SQL | Data analysis |
| Google Cloud Platform (GCP) | Cloud environment |
| BigQuery | Data warehouse |
| Git | Version control |
| GitHub | Source code repository |
| CLI (PowerShell) | Script execution and project management |

---

# Key Concepts Implemented

## REST API

A REST API allows applications to communicate over HTTP and exchange data.

Example:

```python
response = requests.get(url, headers=headers)
```

---

## JSON

JSON (JavaScript Object Notation) is a lightweight data format used for storing and transferring semi-structured data.

Example:

```json
{
    "name": "Stirling",
    "runs": 5,
    "balls": 5
}
```

---

## DataFrame

A DataFrame is a two-dimensional tabular data structure provided by Pandas consisting of rows and columns.

Example:

| name | runs | balls |
|-------|------|------|
| Stirling | 5 | 5 |
| Balbirnie | 34 | 28 |

---

## BigQuery

BigQuery is Google's serverless cloud data warehouse used for storing and analyzing large volumes of data using SQL.

---

# Project Structure

```text
api-data-integration-pipeline/
│
├── extract/
│   └── extract_matches.py
│
├── transform/
│   ├── explore_json.py
│   ├── transform_batting.py
│   └── transform_match_summary.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── README.md
├── .gitignore
└── main.py
```

---

# Datasets Generated

## Batting Scorecard

Contains player-level batting statistics:

- Player Name
- Runs
- Balls Faced
- Fours
- Sixes
- Strike Rate
- Dismissal Information

## Match Summary

Contains match-level statistics:

- Team Name
- Score
- Wickets
- Overs
- Run Rate

---

# BigQuery Integration

The processed datasets were loaded into Google BigQuery to support analytical querying.

Dataset:

```text
cricket_data
```

Tables:

```text
batting_scorecard
match_summary
```

---

# Sample SQL Query

Top Run Scorers:

```sql
SELECT
    name,
    runs
FROM batting_scorecard
ORDER BY runs DESC;
```

---

# Skills Demonstrated

- ETL Pipeline Development
- REST API Integration
- JSON Processing
- Data Transformation
- Python Scripting
- Pandas Data Analysis
- SQL Querying
- Google BigQuery
- Cloud Data Warehousing
- Command Line Interface (CLI)
- Data Engineering Fundamentals

---

# Future Enhancements

- Automated scheduling using Apache Airflow
- Cloud Storage integration
- Incremental data loading
- Data quality monitoring
- Dashboard development using Looker Studio

---

# Author

Developed as a Data Engineering project to demonstrate practical experience in ETL development, API integration, cloud data warehousing, and analytics engineering.