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
import sys

import requests

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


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


def save_as_csv(data: bytes, filename: str) -> None:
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


if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <url> <output_file_path>")
        sys.exit(1)

    url = sys.argv[1]
    output_file_path = sys.argv[2]

    try:
        file_content = fetch_csv_content(url)
        preview_csv_content(file_content, num_rows=10)
        save_as_csv(file_content, output_file_path)
        logging.info("File was successfully saved as " + output_file_path)
    except Exception:
        logging.error("Failed to download file content.")
