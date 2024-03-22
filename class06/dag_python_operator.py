import logging
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from library_extract import extract_table, fetch_html_content, save_as_csv


def extract_regions_dataset(url: str, output_file_path: str):
    try:
        html_content = fetch_html_content(url)
        table = extract_table(html_content)
        save_as_csv(table, output_file_path)
        logging.info("File was successfully saved as " + output_file_path)
    except Exception:
        logging.error("Failed to download file content.")


default_args = {
    "owner": "koupil",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}


with DAG(
    dag_id="dag_python_operator",
    default_args=default_args,
    start_date=datetime(2024, 3, 22),
    schedule_interval="@daily",
) as dag:
    extract_regions_task = PythonOperator(
        task_id="extract_regions_task",
        python_callable=extract_regions_dataset,
        op_kwargs={
            "url": "https://cs.wikipedia.org/wiki/Kraje_v_Česku",
            "output_file_path": "dataset_regions.csv",
        },
    )

extract_regions_task
