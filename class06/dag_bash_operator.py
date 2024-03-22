from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash_operator import BashOperator

default_args = {
    "owner": "koupil",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="dag_bash_operator",
    default_args=default_args,
    description="A simple Apache Airflow workflow to print Wikipedia page content",
    start_date=datetime(2024, 3, 22),
    schedule_interval="@daily",
) as dag:
    # Task 1: Print content of the Wikipedia page
    task_print_web_page = BashOperator(
        task_id="download_wiki_page",
        bash_command="curl https://cs.wikipedia.org/wiki/Kraje_v_Česku",
    )

    # Task 2: Log message indicating the work has finished
    task_finish_work = BashOperator(
        task_id="finish_work",
        bash_command='echo "Work has finished"',
    )

    # Define task dependencies
    task_print_web_page >> task_finish_work
