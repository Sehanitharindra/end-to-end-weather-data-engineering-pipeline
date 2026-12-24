import os
import sys
from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator

sys.path.insert(0, '/opt/airflow')

from src.main import main

start_date = datetime(2023, 1, 1, 12, 10)

default_args = {
    'owner': 'sehani',
    'start_date': start_date,
    'retries': 1,
    'retry_delay': timedelta(seconds=5)
}

with DAG(
    'main_pipeline',
    default_args=default_args,
    schedule='@daily',
    catchup=False
) as dag:

    run_main = PythonOperator(
        task_id='main',
        python_callable=main,
        retries=1,
        retry_delay=timedelta(seconds=15))
    
    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command="cd /opt/airflow/weather_dbt && dbt run --profiles-dir ."
        )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command="cd /opt/airflow/weather_dbt && dbt test --profiles-dir ."
        )

    run_main >> dbt_run >> dbt_test