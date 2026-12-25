# End-to-End Weather Data Pipeline

An end-to-end data engineering project that collects weather data from the **Open-Meteo API**, and transforms the data using Python and Pandas, and loads it into **PostgreSQL**. It uses **dbt** for data transformations and quality testing, while **Apache Airflow** automates and orchestrates the ETL workflow. The entire pipeline runs in a reproducible **Docker** environment.

The project demonstrates core data engineering practices, including API ingestion, ETL, workflow orchestration, data validation, SQL, database management, data transformation, testing, logging, configuration management, containerization, and version control.

---

## Architecture

```text
                    Open-Meteo API
                          │
                          ▼
                  ┌───────────────┐
                  │ Python        │
                  │ Extraction    │
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ Transformation│
                  │ Pandas        │
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ Data Loading  │
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ PostgreSQL    │
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ dbt           │
                  │ Transformations│
                  └───────┬───────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ dbt Tests     │
                  └───────────────┘

        ┌─────────────────────────────────────┐
        │ Apache Airflow                      │
        │ Workflow Orchestration & Automation │
        └─────────────────────────────────────┘

             Docker / Docker Compose

```

## Project Objectives

The main objectives of this project are to:

* Extract weather data from a REST API.
* Transform raw API responses into structured data.
* Store weather data in PostgreSQL.
* Perform analytical transformations using dbt.
* Implement automated data quality tests.
* Automate and orchestrate the ETL workflow using Apache Airflow.
* Schedule and monitor pipeline execution using Airflow DAGs.
* Add logging and error handling.
* Manage configuration separately from application code.
* Containerize the application and database using Docker.
* Use Git and GitHub for version control.

---

## Technology Stack

| Technology     | Purpose                                      |
| -------------- | -------------------------------------------- |
| Python         | Data extraction, transformation and loading |
| Requests       | API communication                           |
| Pandas         | Data transformation                          |
| SQLAlchemy     | Database connection and data loading        |
| PostgreSQL     | Data storage                                 |
| dbt            | Data transformation and testing              |
| Apache Airflow | Workflow orchestration and automation        |
| Docker         | Containerization                             |
| Docker Compose | Multi-container application management       |
| Git            | Version control                              |
| GitHub         | Source code management                       |
---

## Data Source

The project uses the **Open-Meteo API** to retrieve weather information.

The pipeline currently collects weather information such as:

* Temperature
* Relative humidity
* Wind speed
* Timestamp

The location used in the project is **Oulu, Finland**.

Open-Meteo provides weather data through a REST API and does not require an API key for the data used in this project.

---

## Project Structure

```text
weather-data-pipeline/
│
├── airflow/
│   ├── dags/
│   │   └── pipeline.py
│   │
│   ├── logs/
│   │   └── ...
│   │
│   └── plugins/
│       └── ...
│
├── data/
│   └── ...
│
├── logs/
│   └── ...
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── weather_dbt/
│   ├── models/
│   │   └── ...
│   ├── tests/
│   │   └── ...
│   ├── dbt_project.yml
│   └── ...
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md

```
---

## Author

**Sehani Siriwardana**

Data Engineering | Python | SQL | AWS | PostgreSQL | dbt | Docker | Airflow

<!-- ---

## License

This project is intended for educational and portfolio purposes.
# weather-data-pipeline -->