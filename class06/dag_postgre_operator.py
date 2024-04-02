# Copyright (c) 2024 Pavel Koupil
# 
# Permission is hereby granted, free of charge, to any person
# obtaining a copy of this software and associated documentation
# files (the "Software"), to deal in the Software without
# restriction, including without limitation the rights to use,
# copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the
# Software is furnished to do so, subject to the following
# conditions:
# 
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
# 
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
# OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
# NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
# HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
# WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
# FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
# OTHER DEALINGS IN THE SOFTWARE.

import logging
from datetime import datetime, timedelta

from airflow import DAG
from airflow.hooks.postgres_hook import PostgresHook
from airflow.models import BaseOperator
from airflow.models.taskinstance import TaskInstance
from airflow.operators.postgres_operator import PostgresOperator
from airflow.operators.python_operator import PythonOperator
from airflow.utils.decorators import apply_defaults
from library_extract import extract_table, fetch_html_content, save_as_csv
from library_load import DimRegionsQueries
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
        ti.xcom_push(key="dim_regions", value=output_file_path)
        logging.info(
            "Transformed dataset was successfully saved as " + output_file_path
        )
    except Exception as e:
        logging.error(f"Failed to process the data: {e}")


class PostgresBulkLoadOperator(BaseOperator):
    """
    Custom PostgresOperator for bulk loading data into PostgreSQL.
    """

    template_fields = ("table_name", "file_path")

    @apply_defaults
    def __init__(
        self,
        *,
        postgres_conn_id: str,
        table_name: str,
        file_path: str,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.postgres_conn_id = postgres_conn_id
        self.table_name = table_name
        self.file_path = file_path

    def execute(self, context):
        try:
            hook = PostgresHook(postgres_conn_id=self.postgres_conn_id)
            with open(self.file_path, "r") as f:
                columns = f.readline().strip().split(",")
                copy_sql = f"COPY {self.table_name} ({', '.join(columns)}) FROM STDIN WITH CSV HEADER"
                hook.copy_expert(copy_sql, f.name)
        except FileNotFoundError:
            logging.error(f"File '{self.file_path}' not found.")
            raise
        except Exception as ex:
            logging.error(f"An error occurred while reading data from file: {ex}")
            raise


default_args = {"owner": "koupil", "retries": 3, "retry_delay": timedelta(minutes=5)}


with DAG(
    dag_id="dag_postgre_operator",
    default_args=default_args,
    start_date=datetime(2024, 3, 22),
    schedule_interval="@daily",
) as dag:
    extract_regions_task = PythonOperator(
        task_id="extract_regions_task",
        python_callable=extract_regions_dataset,
        op_kwargs={"url": "https://cs.wikipedia.org/wiki/Kraje_v_Česku"},
    )
    transform_regions_task = PythonOperator(
        task_id="transform_regions_task",
        python_callable=transform_regions_dataset,
    )

    drop_table_task = PostgresOperator(
        task_id="drop_table_task",
        sql=DimRegionsQueries.drop_table_query,
        postgres_conn_id="postgres_webik",
    )

    create_table_task = PostgresOperator(
        task_id="create_table_task",
        sql=DimRegionsQueries.create_table_query,
        postgres_conn_id="postgres_webik",
    )

    alter_table_task = PostgresOperator(
        task_id="alter_table_task",
        sql=DimRegionsQueries.alter_table_query,
        postgres_conn_id="postgres_webik",
    )

    insert_data_task = PostgresBulkLoadOperator(
        task_id="insert_data_task",
        postgres_conn_id="postgres_webik",
        table_name="dim_regions",
        file_path="{{ ti.xcom_pull(task_ids='transform_regions_task', key='dim_regions') }}",
    )

    (
        extract_regions_task
        >> transform_regions_task
        >> drop_table_task
        >> create_table_task
        >> insert_data_task
        >> alter_table_task
    )
