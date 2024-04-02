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
from io import BytesIO
from typing import Any, Dict, List

import pandas as pd
import requests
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


def read_urls(urls_file: str) -> List[str]:
    """
    Read URLs from a text file.

    Args:
        urls_file (str): Path to the file containing URLs.

    Returns:
        List[str]: List of URLs.
    """
    try:
        with open(urls_file, "r") as file:
            urls = [line.strip() for line in file.readlines()]
        return urls
    except Exception as e:
        logging.error(f"An error occurred while reading URLs from the file: {e}")
        raise


def fetch_xslx_content(url: str) -> BytesIO:
    """
    Fetch Excel content from a URL.

    Args:
        url (str): URL of the Excel file.

    Returns:
        BytesIO: Excel content.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad responses
        return BytesIO(response.content)
    except requests.exceptions.RequestException as e:
        logging.error(f"Error downloading Excel file from URL: {e}")
        raise


def create_header() -> Dict[str, List[Any]]:
    """
    Create an empty header for storing data.

    Returns:
        Dict[str, List[Any]]: Empty header.
    """
    return {"region": [], "population": [], "year": []}


def append_data(data: Dict[str, List[Any]], input_content: BytesIO) -> None:
    """
    Append data from Excel content to the header.

    Args:
        data (Dict[str, List[Any]]): Header to which data will be appended.
        input_content (BytesIO): Excel content.
    """
    try:
        df = pd.read_excel(input_content, header=None)
        year = str(df.iloc[2, 0])[-4:]

        df = pd.read_excel(input_content, skiprows=5)
        for column in df.columns[2:16]:
            region = df.iloc[0][column]
            index_of_dash = region.find("-")
            if index_of_dash != -1:
                region = region[:index_of_dash] + region[index_of_dash + 2 :]
            data["region"].append(region.strip())
            data["population"].append(df.iloc[1][column])
            data["year"].append(year)
    except Exception as e:
        logging.error(f"An error occurred while appending data: {e}")
        raise


def save_as_csv2(data: Dict[str, List[Any]], output_file: str) -> None:
    """
    Save data as CSV.

    Args:
        data (Dict[str, List[Any]]): Data to be saved.
        output_file (str): Path to the output CSV file.
    """
    try:
        df = pd.DataFrame(data)
        df.to_csv(output_file, index=False)
    except Exception as e:
        logging.error(f"An error occurred while saving data to CSV: {e}")
        raise


def fetch_csv_content(url: str) -> bytes:
    """
    Fetch CSV content from a URL.

    Args:
        url (str): The URL to download the CSV file from.

    Returns:
        bytes: The content of the CSV file as bytes.

    Raises:
        requests.exceptions.RequestException: If an error occurs while downloading the file.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception if unable to download file content
        return response.content
    except requests.exceptions.RequestException as e:
        logging.error(f"Error downloading file from URL: {e}")
        raise


def preview_csv_content(data: bytes, num_rows: int = 10) -> None:
    """
    Preview the content of a CSV file.

    Args:
        data (bytes): The content of the CSV file as bytes.
        num_rows (int, optional): Number of rows to preview. Defaults to 10.

    Raises:
        Exception: If an error occurs while previewing the CSV content.
    """
    try:
        decoded_data = data.decode("utf-8")
        csv_reader = csv.DictReader(decoded_data.splitlines())

        logging.info(f"Preview of the first {num_rows} rows of the CSV file:")
        for i, row in enumerate(csv_reader):
            if i >= num_rows:
                break
            logging.info(row)
    except Exception as e:
        logging.error(f"Error previewing CSV content: {e}")


def save_as_csv3(data: bytes, filename: str) -> None:
    """
    Save CSV content to a file.

    Args:
        data (bytes): The content of the CSV file as bytes.
        filename (str): The path to save the CSV file.

    Raises:
        Exception: If an error occurs while saving the data as a CSV file.
    """
    try:
        with open(filename, "wb") as f:
            f.write(data)
    except Exception as e:
        logging.error(f"Error saving data as CSV file: {e}")
        raise


def fetch_json_content(url: str) -> dict:
    """
    Fetch JSON content from a URL.

    Args:
        url (str): The URL to download the JSON file from.

    Returns:
        dict: The JSON content as a dictionary.

    Raises:
        requests.exceptions.RequestException: If an error occurs while downloading the file.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception if unable to download file content
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching JSON file from URL: {e}")
        raise


def preview_json_content(data: dict, num_rows: int = 10) -> None:
    """
    Preview the content of a JSON file.

    Args:
        data (dict): The JSON content as a dictionary.
        num_rows (int, optional): Number of rows to preview. Defaults to 10.

    Raises:
        Exception: If an error occurs while previewing the JSON content.
    """
    try:
        logging.info("First 10 documents:")
        for i, document in enumerate(data[:num_rows]):
            logging.info(f"{document}")
    except Exception as e:
        logging.error(f"Error printing the first {num_rows} documents: {e}")
        raise


def save_as_json(data: dict, file_path: str) -> None:
    """
    Save JSON content to a file.

    Args:
        data (dict): The JSON content as a dictionary.
        file_path (str): The path to save the JSON file.

    Raises:
        Exception: If an error occurs while saving the data to a local file.
    """
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except Exception as e:
        logging.error(f"Error saving content to a local file: {e}")
        raise
