import csv
import logging
from datetime import datetime, timedelta
from typing import List

import requests
from airflow.decorators import dag, task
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
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching URL: {e}")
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
    except IndexError as e:
        logging.error(f"IndexError: {e}")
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
    except Exception as e:
        logging.error(f"An unexpected error occurred while previewing the table: {e}")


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
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
        raise


default_args = {"owner": "koupil", "retries": 3, "retry_delay": timedelta(minutes=5)}


@dag(
    dag_id="dag_extract_region_data",
    default_args=default_args,
    start_date=datetime(2024, 3, 20),
    schedule_interval="@daily",
)
def extract_workflow():
    @task()
    def extract_region_data(url: str, output_file_path: str):
        try:
            html_content = fetch_html_content(url)
            table = extract_table(html_content)
            preview_table(table, num_rows=10)
            save_as_csv(table, output_file_path)
            logging.info("File was successfully saved as " + output_file_path)
        except Exception:
            logging.error("Failed to download file content.")

    extract_region_data(
        url="https://cs.wikipedia.org/wiki/Kraje_v_Česku",
        output_file_path="dataset_regions.csv",
    )


dag_extract__region_data = extract_workflow()
