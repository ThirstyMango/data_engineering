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

import json
import logging
import sys

import requests

# Logging configuration
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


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


if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <url> <output_file_path>")
        sys.exit(1)

    url = sys.argv[1]
    output_file_path = sys.argv[2]

    try:
        json_data = fetch_json_content(url)
        preview_json_content(json_data, num_rows=10)
        save_as_json(json_data, output_file_path)
        logging.info("File was successfully saved as " + output_file_path)
    except Exception:
        logging.error("Failed to download file content.")
