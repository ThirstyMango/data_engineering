import logging
from datetime import datetime, timedelta

from airflow import DAG
from airflow.models.taskinstance import TaskInstance
from airflow.operators.python_operator import PythonOperator
from library_extract import extract_table, fetch_html_content, save_as_csv
from library_transform import (add_surrogate_key, format_numbers,
                               load_csv_to_dataframe, project_columns,
                               rename_columns, save_dataframe_to_csv)


def extract_regions_dataset(url: str, ti: TaskInstance):
    output_file_path = f"dataset_regions_{ti.run_id}.csv"
    try:
        html_content = fetch_html_content(url)
        table = extract_table(html_content)
        save_as_csv(table, output_file_path)
        ti.xcom_push(key="initial_dataset", value=output_file_path)
        logging.info("File was successfully saved as " + output_file_path)
    except Exception:
        logging.error("Failed to download file content.")


def transform_regions_dataset(ti: TaskInstance):
    input_file_path = ti.xcom_pull(
        task_ids="extract_regions_task", key="initial_dataset"
    )
    output_file_path = f"dim_regions_{ti.run_id}.csv"

    try:
        dataframe = load_csv_to_dataframe(input_file_path)
        dataframe = add_surrogate_key(dataframe, "region_id")
        dataframe = project_columns(
            dataframe, ["region_id", "Název kraje  (kraj)", "Rozloha  (km²)"]
        )
        dataframe = rename_columns(
            dataframe,
            {"Název kraje  (kraj)": "region_name", "Rozloha  (km²)": "region_area"},
        )
        dataframe = format_numbers(dataframe, "region_area")
        save_dataframe_to_csv(dataframe, output_file_path)
        logging.info(
            "Transformed dataset was successfully saved as " + output_file_path
        )
    except Exception as e:
        logging.error(f"Failed to process the data: {e}")


default_args = {
    "owner": "koupil",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}


with DAG(
    dag_id="dag_xcoms",
    default_args=default_args,
    start_date=datetime(2024, 3, 22),
    schedule_interval="@daily",
) as dag:
    extract_regions_task = PythonOperator(
        task_id="extract_regions_task",
        python_callable=extract_regions_dataset,
        op_kwargs={
            "url": "https://cs.wikipedia.org/wiki/Kraje_v_Česku",
        },
    )
    transform_regions_task = PythonOperator(
        task_id="transform_regions_task",
        python_callable=transform_regions_dataset,
    )

extract_regions_task >> transform_regions_task
