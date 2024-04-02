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
