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

import csv
import logging
from datetime import datetime, timedelta
from typing import List

import pandas as pd
import requests
from airflow.decorators import dag, task
from airflow.hooks.postgres_hook import PostgresHook
from lxml import html


def fetch_html_content(url: str) -> html.HtmlElement:
    """
    Fetch HTML content from a URL.

    Args:
        url (str): The URL to fetch HTML content from.

    Returns:
        html.HtmlElement: The parsed HTML content.

    Raises:
        requests.exceptions.RequestException: If an error occurs while fetching the URL.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad responses
        html_content: bytes = response.content
        return html.fromstring(html_content)
    except requests.exceptions.RequestException as ex:
        logging.error(f"Error fetching URL: {ex}")
        raise


def extract_table(tree: html.HtmlElement) -> List[List[str]]:
    """
    Extract table data from HTML content.

    Args:
        tree (html.HtmlElement): The parsed HTML content.

    Returns:
        List[List[str]]: The extracted table data as a list of lists.

    Raises:
        IndexError: If an index error occurs while extracting table data.
    """
    try:
        tables = tree.xpath("//table")
        rows = tables[0].xpath(".//tr")
        table_data = []
        for row in rows[:15]:
            data = [td.text_content().strip() for td in row.xpath(".//th | .//td")]
            table_data.append(data)
        return table_data
    except IndexError as ex:
        logging.error(f"IndexError: {ex}")
        raise


def preview_table(table: List[List[str]], num_rows: int = 10) -> None:
    """
    Preview the content of a table.

    Args:
        table (List[List[str]]): The table data as a list of lists.
        num_rows (int, optional): Number of rows to preview. Defaults to 10.

    Raises:
        Exception: If an unexpected error occurs while previewing the table.
    """
    try:
        logging.info(f"Preview of the first {num_rows} rows of the table:")
        for row in table[:num_rows]:
            logging.info(row)
    except Exception as ex:
        logging.error(f"An unexpected error occurred while previewing the table: {ex}")


def save_as_csv(data: List[List[str]], filename: str) -> None:
    """
    Save table data as CSV.

    Args:
        data (List[List[str]]): The table data as a list of lists.
        filename (str): The name of the CSV file to save.

    Raises:
        Exception: If an unexpected error occurs while saving the data to CSV.
    """
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            for row in data:
                writer.writerow(row)
    except Exception as ex:
        logging.error(f"An unexpected error occurred: {ex}")
        raise


def load_csv_to_dataframe(file_path: str) -> pd.DataFrame:
    """
    Loads data from a CSV file into a pandas DataFrame.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        pd.DataFrame: Data in the form of a pandas DataFrame.

    Raises:
        Exception: If loading the file fails.
    """
    try:
        dataframe = pd.read_csv(file_path)
        return dataframe
    except Exception as ex:
        logging.error(f"Error loading CSV file: {ex}")
        raise


def add_surrogate_key(dataframe: pd.DataFrame, ident_name: str) -> pd.DataFrame:
    """
    Adds a surrogate key to a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to which the key should be added.
        ident_name (str): Name of the column for the surrogate key.

    Returns:
        pd.DataFrame: DataFrame with the added surrogate key.

    Raises:
        Exception: If adding the key fails.
    """
    try:
        dataframe[ident_name] = range(1, len(dataframe) + 1)
        return dataframe
    except Exception as ex:
        logging.error(f"Error adding surrogate key: {ex}")
        raise


def project_columns(dataframe: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Projects columns in a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame from which columns should be selected.
        columns (list): List of column names to keep.

    Returns:
        pd.DataFrame: DataFrame with selected columns.

    Raises:
        Exception: If projecting columns fails.
    """
    try:
        return dataframe[columns]
    except Exception as ex:
        logging.error(f"Error projecting columns: {ex}")
        raise


def rename_columns(dataframe: pd.DataFrame, column_names: dict) -> pd.DataFrame:
    """
    Renames columns in a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to be renamed.
        column_names (dict): Dictionary where keys are original column names and values are new names.

    Returns:
        pd.DataFrame: DataFrame with renamed columns.

    Raises:
        Exception: If renaming columns fails.
    """
    try:
        return dataframe.rename(columns=column_names, copy=False)
    except Exception as ex:
        logging.error(f"Error renaming columns: {ex}")
        raise


def format_numbers(dataframe: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    Formats numbers in a column of a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame in which numbers should be formatted.
        column (str): Name of the column with numbers.

    Returns:
        pd.DataFrame: DataFrame with formatted numbers.

    Raises:
        Exception: If formatting numbers fails.
    """
    try:
        dataframe[column] = (
            dataframe[column].str.replace(r"\s+", "", regex=True).str.replace(",", ".")
        )
        return dataframe
    except Exception as ex:
        logging.error(f"Error formatting numbers: {ex}")
        raise


def save_dataframe_to_csv(dataframe: pd.DataFrame, file_path: str) -> None:
    """
    Saves a pandas DataFrame to a CSV file.

    Args:
        dataframe (pd.DataFrame): DataFrame to be saved.
        file_path (str): Path to the output CSV file.

    Raises:
        Exception: If saving the DataFrame to a CSV file fails.
    """
    try:
        dataframe.to_csv(file_path, index=False)
        logging.info(f"Result has been saved to the file: {file_path}")
    except Exception as ex:
        logging.error(f"Failed to save the result to CSV file: {ex}")
        raise


class DimRegionsQueries:
    """
    Contains SQL queries related to the dim_regions table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_regions;
    """

    create_table_query = """
    CREATE TABLE dim_regions (
        region_id INTEGER,
        region_name VARCHAR(255),
        region_area FLOAT
    );
    """

    insert_query = """
    INSERT INTO dim_regions (region_id, region_name, region_area)
    VALUES %s;
    """

    alter_table_query = """
    ALTER TABLE dim_regions
    ADD CONSTRAINT dim_regions_pk PRIMARY KEY (region_id);
    """


default_args = {"owner": "koupil", "retries": 3, "retry_delay": timedelta(minutes=5)}


@dag(
    dag_id="dag_taskflow",
    default_args=default_args,
    start_date=datetime(2024, 3, 25),
    schedule_interval="@daily",
    catchup=False,
)
def etl_regions():
    @task()
    def extract_regions_dataset(url: str) -> str:
        try:
            output_file_path = "dataset_regions.csv"
            html_content = fetch_html_content(url)
            table = extract_table(html_content)
            save_as_csv(table, output_file_path)
            logging.info("File was successfully saved as " + output_file_path)
            return output_file_path
        except Exception:
            logging.error("Failed to download file content.")
            raise

    @task()
    def transform_regions_dataset(input_file_path: str) -> str:
        output_file_path = "TODO.CSV"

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
            return output_file_path
        except Exception as ex:
            logging.error(f"Failed to process the data: {ex}")
            raise

    @task
    def drop_table(ddl_statement: str) -> None:
        hook = PostgresHook(postgres_conn_id="postgres_webik")
        hook.run(ddl_statement)

    @task
    def create_table(ddl_statement: str) -> None:
        hook = PostgresHook(postgres_conn_id="postgres_webik")
        hook.run(ddl_statement)

    @task
    def alter_table(ddl_statement: str) -> None:
        hook = PostgresHook(postgres_conn_id="postgres_webik")
        hook.run(ddl_statement)

    @task
    def insert_data(insert_query: str, file_path: str) -> None:
        try:
            hook = PostgresHook(postgres_conn_id="postgres_webik")

            with open(file_path, "r") as f:
                columns = f.readline().strip().split(",")
                # Assuming first line contains column names
                copy_sql = f"COPY dim_regions ({', '.join(columns)}) FROM STDIN WITH CSV HEADER"
                hook.copy_expert(copy_sql, f.name)
        except Exception as ex:
            logging.error(f"An error occurred while inserting data from file: {ex}")
            raise

    input_file_path = extract_regions_dataset(
        url="https://cs.wikipedia.org/wiki/Kraje_v_Česku"
    )
    data_file = transform_regions_dataset(input_file_path)

    (
        input_file_path
        >> data_file
        >> drop_table(DimRegionsQueries.drop_table_query)
        >> create_table(DimRegionsQueries.create_table_query)
        >> insert_data(DimRegionsQueries.insert_query, data_file)
        >> alter_table(DimRegionsQueries.alter_table_query)
    )


etl_regions = etl_regions()
