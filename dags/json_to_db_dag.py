from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import os
from process_json import process_json
from load_to_db import load_to_db

DATA_DIR = '/opt/airflow/data/new_data'

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'retries': 1,
}

with DAG(
    'json_to_db_dag',
    default_args=default_args,
    description='Обработка JSON файлов и загрузка в MariaDB',
    schedule_interval=None,
    start_date=datetime(2025, 1, 1),
    catchup=False
) as dag:

    def load_sessions():
        """Сначала записываем все sessions"""
        for filename in os.listdir(DATA_DIR):
            if filename.startswith('ga_sessions') and filename.endswith('.json'):
                file_path = os.path.join(DATA_DIR, filename)
                print(f"\n=== Начало обработки sessions: {filename} ===")
                df = process_json(file_path)
                load_to_db(df, table_name='sessions')
                print(f"=== Конец обработки {filename}, записано в sessions ===\n")

    def load_hits():
        """Затем записываем все hits"""
        for filename in os.listdir(DATA_DIR):
            if filename.startswith('ga_hits') and filename.endswith('.json'):
                file_path = os.path.join(DATA_DIR, filename)
                print(f"\n=== Начало обработки hits: {filename} ===")
                df = process_json(file_path)
                load_to_db(df, table_name='hits')
                print(f"=== Конец обработки {filename}, записано в hits ===\n")

    task_sessions = PythonOperator(
        task_id='load_sessions_task',
        python_callable=load_sessions
    )

    task_hits = PythonOperator(
        task_id='load_hits_task',
        python_callable=load_hits
    )

    task_sessions >> task_hits  # hits ждут, пока sessions будут загружены
