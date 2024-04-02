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
import sys
from io import BytesIO
from typing import Any, Dict, List

import pandas as pd
import requests

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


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


def save_as_csv(data: Dict[str, List[Any]], output_file: str) -> None:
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


if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <urls_file> <output_file_path>")
        sys.exit(1)

    urls_file = sys.argv[1]
    output_file_path = sys.argv[2]

    try:
        urls = read_urls(urls_file)
        data = create_header()

        for url in urls:
            excel_content = fetch_xslx_content(url)
            append_data(data, excel_content)

        save_as_csv(data, output_file_path)
        logging.info("File was successfully saved as " + output_file_path)
    except Exception:
        logging.error("Failed to download file content.")
