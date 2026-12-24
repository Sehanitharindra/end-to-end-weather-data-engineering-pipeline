# End-to-End Weather Data Pipeline

An end-to-end data engineering project that collects weather data from the **Open-Meteo API**, transforms and validates the data using Python and Pandas, loads it into **PostgreSQL**, applies data transformations and quality tests using **dbt**, and runs the pipeline in a reproducible **Docker** environment.

The project demonstrates core data engineering practices including API ingestion, ETL, data validation, SQL, database management, data transformation, testing, logging, configuration management, containerization, and version control.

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
                  │ Data          │
                  │ Load          │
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

             Docker / Docker Compose
```

---

## Project Objectives

The main objectives of this project are to:

* Extract weather data from a REST API.
* Transform raw API responses into structured data.
* Validate data before loading it into the database.
* Store weather data in PostgreSQL.
* Perform analytical transformations using dbt.
* Implement automated data quality tests.
* Add logging and error handling.
* Manage configuration separately from application code.
* Containerize the application and database using Docker.
* Use Git and GitHub for version control.

---

## Technology Stack

| Technology     | Purpose                                     |
| -------------- | ------------------------------------------- |
| Python         | Data extraction, transformation and loading |
| Requests       | API communication                           |
| Pandas         | Data transformation                         |
| SQLAlchemy     | Database connection and data loading        |
| PostgreSQL     | Data storage                                |
| dbt            | Data transformation and testing             |
| Docker         | Containerization                            |
| Docker Compose | Multi-container application management      |
| Git            | Version control                             |
| GitHub         | Source code management                      |
| DBeaver        | Database exploration and SQL development    |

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
├── data/
│   └── ...
│
├── logs/
│   └── ...
│
├── sql/
│   └── ...
│
├── src/
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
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

## Pipeline Workflow

### 1. Extract

The Python extraction module sends a request to the Open-Meteo API.

```text
Open-Meteo API
       ↓
HTTP Request
       ↓
JSON Response
```

The API response is retrieved and passed to the transformation stage.

---

### 2. Transform

The raw API response is converted into a structured Pandas DataFrame.

Transformation steps include:

* Selecting required fields.
* Renaming columns.
* Converting data types.
* Formatting timestamps.
* Preparing the data for PostgreSQL.

```text
Raw JSON
   ↓
Pandas DataFrame
   ↓
Cleaned DataFrame
```

---

### 3. Validate

Before loading the data, validation checks are performed to ensure that the data meets the expected requirements.

Examples include:

* Humidity must be between 0 and 100.
* Wind speed must not be negative.
* Timestamp values must be valid.
* Required values must not be missing.
* Duplicate records should be avoided.

Invalid data is handled before it reaches the database.

---

### 4. Load

The transformed and validated data is loaded into PostgreSQL.

```text
Pandas DataFrame
       ↓
SQLAlchemy
       ↓
PostgreSQL
       ↓
weather_data
```

The database can be explored and queried using DBeaver or the PostgreSQL command line.

Example:

```sql
SELECT *
FROM weather_data
LIMIT 10;
```

---

## Database

The main PostgreSQL database is:

```text
weather_db
```

The project stores weather observations in a weather data table.

Example fields include:

```text
timestamp
temperature
humidity
wind_speed
```

The database is running inside a Docker container, making the development environment reproducible.

---

# dbt

dbt is used to transform and test the data stored in PostgreSQL.

The dbt project contains models and data quality tests.

Example transformation:

```text
PostgreSQL
     │
     ▼
Raw Weather Data
     │
     ▼
dbt Models
     │
     ▼
Transformed Data
```

## dbt Tests

Custom data quality tests are included to verify important business rules.

### Humidity range

Humidity must remain within the valid range:

```text
0 <= humidity_percent <= 100
```

### Wind speed

Wind speed must not be negative:

```text
wind_speed_kmh >= 0
```

### Timestamp uniqueness

Timestamp values are tested for uniqueness to prevent duplicate observations.

Run the dbt tests with:

```bash
dbt test
```

A successful test run confirms that the configured data quality rules are passing.

---

# Logging

The pipeline includes logging to make execution easier to monitor and debug.

Example events that can be logged include:

```text
Pipeline started
API request successful
Data transformation completed
Data validation completed
Data loaded successfully
Pipeline completed
```

Errors are also logged to help identify problems with:

* API requests
* Data transformation
* Validation
* Database connections
* Data loading

---

# Configuration

Configuration values are separated from the main application logic.

Examples include:

* API URL
* Latitude
* Longitude
* Database host
* Database port
* Database name
* Database user
* Database password

Sensitive credentials should not be committed to GitHub.

The `.gitignore` file is used to prevent sensitive or unnecessary files from being committed.

---

# Docker

Docker is used to provide a reproducible development environment.

The project uses Docker Compose to manage the required containers.

Example architecture:

```text
Docker Compose
      │
      ├── PostgreSQL
      │
      └── Python Application
```

Start the containers with:

```bash
docker compose up
```

To run the containers in the background:

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

Stop the containers:

```bash
docker compose down
```

---

# Running the Project

## Prerequisites

Install:

* Docker Desktop
* Git
* Python 3.x
* DBeaver (optional)
* dbt

---

## 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

Move into the project directory:

```bash
cd weather-data-pipeline
```

---

## 2. Start Docker

Make sure Docker Desktop is running.

Start the project:

```bash
docker compose up
```

---

## 3. Run the Pipeline

Run the Python pipeline using the project's configured method.

For example:

```bash
python src/main.py
```

The pipeline performs:

```text
Extract
   ↓
Transform
   ↓
Validate
   ↓
Load
```

---

## 4. Verify PostgreSQL

Connect to the PostgreSQL database using DBeaver or `psql`.

Example:

```sql
SELECT COUNT(*)
FROM weather_data;
```

Then inspect the records:

```sql
SELECT *
FROM weather_data
ORDER BY timestamp DESC
LIMIT 10;
```

---

## 5. Run dbt

Navigate to the dbt project:

```bash
cd weather_dbt
```

Check the dbt connection:

```bash
dbt debug
```

Run the models:

```bash
dbt run
```

Run the tests:

```bash
dbt test
```

---

# Data Quality

Data quality is treated as an important part of the pipeline rather than as a separate step after loading.

The project validates:

| Check           | Requirement      |
| --------------- | ---------------- |
| Humidity        | 0–100%           |
| Wind speed      | ≥ 0              |
| Timestamp       | Valid and unique |
| Required fields | Not null         |
| Data types      | Expected types   |

The dbt tests provide an additional layer of validation after the data has been loaded.

---

# Error Handling

The pipeline includes error handling for common failure scenarios.

Examples:

```text
API unavailable
     ↓
Exception handling
     ↓
Error logged
```

and:

```text
PostgreSQL unavailable
     ↓
Connection error
     ↓
Error logged
```

This prevents failures from being silently ignored and makes troubleshooting easier.

---

<!-- # Git Workflow

Git is used to track development progress.

Example workflow:

```bash
git status

git add .

git commit -m "Add weather data extraction"

git push
```

Development was performed incrementally so that individual stages of the pipeline could be tracked through Git history.

--- -->

# Future Improvements

The current version focuses on building a reliable batch ETL pipeline.

Possible future improvements include:

* [ ] Add Apache Airflow for workflow orchestration.
* [ ] Add Kafka for real-time weather data streaming.
* [ ] Add Apache Spark for large-scale processing.
* [ ] Add AWS S3 as a data lake.
* [ ] Deploy PostgreSQL using a cloud service.
* [ ] Add CI/CD using GitHub Actions.
* [ ] Add automated monitoring and alerting.
* [ ] Add a Power BI dashboard.
* [ ] Add multiple Finnish cities.
* [ ] Add historical weather data.
* [ ] Add weather forecasting and analytics.

---

# Key Learning Outcomes

Through this project, I gained practical experience in:

* Designing an end-to-end ETL pipeline.
* Working with REST APIs.
* Extracting and transforming data using Python and Pandas.
* Working with PostgreSQL.
* Writing SQL queries.
* Implementing data validation.
* Implementing logging and error handling.
* Building data transformations with dbt.
* Writing dbt data quality tests.
* Containerizing applications with Docker.
* Managing multi-container applications with Docker Compose.
* Using Git and GitHub for version control.

---

# Project Status

**Status:** Completed – Version 1.0

The current version includes:

* ✅ API data extraction
* ✅ Python ETL pipeline
* ✅ Data transformation
* ✅ Data validation
* ✅ PostgreSQL storage
* ✅ SQL analysis
* ✅ Logging
* ✅ Error handling
* ✅ dbt transformations
* ✅ dbt data quality tests
* ✅ Docker
* ✅ Docker Compose
* ✅ Git/GitHub version control

---

## Author

**Sehani Siriwardana**

Data Engineering | Python | SQL | AWS | PostgreSQL | dbt | Docker

<!-- ---

## License

This project is intended for educational and portfolio purposes.
# weather-data-pipeline -->