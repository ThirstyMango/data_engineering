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

#!/usr/bin/env python3

import json
import logging
import sys

import pandas as pd

# Logging configuration
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def load_json_to_dataframe(file_path: str) -> pd.DataFrame:
    """
    Loads JSON data from a file into a pandas DataFrame.

    Args:
        file_path (str): Path to the JSON file.

    Returns:
        pd.DataFrame: DataFrame containing the JSON data.

    Raises:
        Exception: If loading the JSON data fails.
    """
    with open(file_path, "r") as file:
        json_data = json.load(file)

    try:
        dataframe = pd.json_normalize(json_data)
        return dataframe
    except Exception as e:
        logging.error(f"Error loading JSON data into DataFrame: {e}")
        raise


def select_interesting_rows(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Selects rows from a DataFrame based on specific criteria.

    Args:
        dataframe (pd.DataFrame): DataFrame to be filtered.

    Returns:
        pd.DataFrame: Filtered DataFrame.

    Raises:
        Exception: If selecting rows fails.
    """
    try:
        selected_rows = dataframe[
            (dataframe["uzemi_cis"] == "100")
            & (
                dataframe["ozp_txt"].isin(
                    [
                        "Ekologické nakládání s odpady",
                        "Ekologické nakládání s odpadními vodami",
                    ]
                )
            )
        ]
        return selected_rows
    except Exception as e:
        logging.error(f"Error selecting documents: {e}")
        raise


def project_columns(dataframe: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Projects specific columns from a DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to be projected.
        columns (list): List of column names to be projected.

    Returns:
        pd.DataFrame: DataFrame with projected columns.

    Raises:
        Exception: If projecting columns fails.
    """
    try:
        return dataframe[columns]
    except Exception as e:
        logging.error(f"Error performing column projection: {e}")
        raise


def rename_columns(dataframe: pd.DataFrame, column_names: dict) -> pd.DataFrame:
    """
    Renames columns in a DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to be renamed.
        column_names (dict): Dictionary containing column name mappings.

    Returns:
        pd.DataFrame: DataFrame with renamed columns.

    Raises:
        Exception: If renaming columns fails.
    """
    try:
        return dataframe.rename(columns=column_names, copy=False)
    except Exception as e:
        logging.error(f"Error renaming columns: {e}")
        raise


def encode_region_names(dataframe: pd.DataFrame, column_name: str) -> pd.DataFrame:
    """
    Encodes region names to numeric values in a DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame containing region names.
        column_name (str): Name of the column to encode its values.

    Returns:
        pd.DataFrame: DataFrame with encoded region names.

    Raises:
        Exception: If encoding region names fails.
    """
    try:
        region_mapping = {
            "Hlavní město Praha": 1,
            "Středočeský kraj": 2,
            "Jihočeský kraj": 3,
            "Plzeňský kraj": 4,
            "Karlovarský kraj": 5,
            "Ústecký kraj": 6,
            "Liberecký kraj": 7,
            "Královéhradecký kraj": 8,
            "Pardubický kraj": 9,
            "Kraj Vysočina": 10,
            "Jihomoravský kraj": 11,
            "Olomoucký kraj": 12,
            "Moravskoslezský kraj": 13,
            "Zlínský kraj": 14,
        }
        dataframe[column_name] = dataframe[column_name].map(region_mapping)
        return dataframe
    except Exception as e:
        logging.error(f"Error replacing values in the 'region_ref' column: {e}")
        raise


def filter_empty_values(dataframe: pd.DataFrame, column_name: str) -> pd.DataFrame:
    """
    Filters rows with empty values in a specific column.

    Args:
        dataframe (pd.DataFrame): DataFrame to be filtered.
        column_name (str): Name of the column to be checked for empty values.

    Returns:
        pd.DataFrame: DataFrame with empty values filtered out.

    Raises:
        Exception: If filtering empty values fails.
    """
    try:
        filtered_rows = dataframe[pd.to_numeric(dataframe[column_name], errors='coerce').notnull()]
        return filtered_rows
    except Exception as e:
        logging.error(f"Error filtering empty values: {e}")
        raise


def normalize(dataframe: pd.DataFrame, columns: list, ident_name: str) -> pd.DataFrame:
    """
    Normalizes specified columns in a DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to be normalized.
        columns (list): List of column names to be normalized.
        ident_name (str): Name of the new identifier column.

    Returns:
        pd.DataFrame: DataFrame with normalized columns.

    Raises:
        Exception: If normalization fails.
    """
    try:
        categories = dataframe[columns].copy()
        categories.drop_duplicates(subset=columns, inplace=True)
        categories[ident_name] = range(1, len(categories) + 1)

        dataframe = pd.merge(dataframe, categories, on=columns, how="left")
        dataframe.drop(columns, axis=1, inplace=True)
        dataframe = rename_columns(dataframe, {"cate_id": "cate_ref"})

        return dataframe, categories
    except Exception as e:
        logging.error(f"Error disaggregating columns: {e}")
        raise


def save_dataframe_to_csv(dataframe: pd.DataFrame, file_path: str):
    """
    Saves a DataFrame to a CSV file.

    Args:
        dataframe (pd.DataFrame): DataFrame to be saved.
        file_path (str): Path to the output CSV file.

    Raises:
        Exception: If saving the DataFrame fails.
    """
    try:
        dataframe.to_csv(file_path, index=False)
        logging.info(f"Result has been saved to the file: {file_path}")
    except Exception as e:
        logging.error(f"Error saving DataFrame to file: {e}")
        raise


if __name__ == "__main__":
    if len(sys.argv) != 4:
        logging.error(
            "Usage: python script.py <input_file_path> <output_file_path1> <output_file_path2>"
        )
        sys.exit(1)

    input_file_path = sys.argv[1]
    output_file_path = sys.argv[2]
    output_file_path2 = sys.argv[3]

    try:
        dataframe = load_json_to_dataframe(input_file_path)

        dataframe = select_interesting_rows(dataframe)
        dataframe = project_columns(
            dataframe, ["hodnota", "ukazatel_txt", "ozp_txt", "uzemi_txt", "rok"]
        )
        dataframe = rename_columns(
            dataframe,
            {
                "hodnota": "expenses_amount",
                "ukazatel_txt": "ukazatel",
                "ozp_txt": "ozp",
                "uzemi_txt": "region_ref",
                "rok": "year",
            },
        )
        dataframe = encode_region_names(dataframe, "region_ref")
        dataframe = filter_empty_values(dataframe, "expenses_amount")
        dataframe, categories = normalize(dataframe, ["ukazatel", "ozp"], "cate_id")

        save_dataframe_to_csv(dataframe, output_file_path)
        save_dataframe_to_csv(categories, output_file_path2)
    except Exception as e:
        logging.error(f"Failed to process the data: {e}")
