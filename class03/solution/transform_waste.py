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

import logging
import sys

import pandas as pd

# Logging configuration
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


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
    except Exception as e:
        logging.error(f"Error loading CSV file: {e}")
        raise


def select_rows(
    dataframe: pd.DataFrame, property_name: str, property_value: int
) -> pd.DataFrame:
    """
    Selects rows based on a property value from a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame from which rows should be selected.
        property_name (str): Name of the property for selection.
        property_value (int): Value of the property for selection.

    Returns:
        pd.DataFrame: DataFrame with selected rows.

    Raises:
        Exception: If selecting rows fails.
    """
    try:
        selected_data = dataframe[dataframe[property_name] == property_value]
        return selected_data
    except Exception as e:
        logging.error(f"Error selecting rows: {e}")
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
    except Exception as e:
        logging.error(f"Error performing column projection: {e}")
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
    except Exception as e:
        logging.error(f"Error renaming columns: {e}")
        raise


def encode_region_names(dataframe: pd.DataFrame, column_name: str) -> pd.DataFrame:
    """
    Encodes region names to numeric values in a pandas DataFrame.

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
        logging.error(f"Error converting values in {column_name} column: {e}")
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
    Normalizes data in a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to be normalized.
        columns (list): List of columns to be used for normalization.
        ident_name (str): Name for the identifier column.

    Returns:
        pd.DataFrame: Normalized DataFrame.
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
    except Exception as e:
        logging.error(f"Failed to save the result to CSV file: {e}")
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
        dataframe = load_csv_to_dataframe(input_file_path)

        selected_data = select_rows(dataframe, "uzemi_cis", 100)
        selected_data = project_columns(
            selected_data, ["uzemi_txt", "stapro_txt", "cznace_txt", "hodnota", "rok"]
        )
        selected_data = rename_columns(
            selected_data,
            {
                "uzemi_txt": "region_ref",
                "stapro_txt": "stapro",
                "cznace_txt": "cznace",
                "hodnota": "waste_amount",
                "rok": "year",
            },
        )
        selected_data = encode_region_names(selected_data, "region_ref")
        selected_data = filter_empty_values(selected_data, "waste_amount")
        selected_data, categories = normalize(
            selected_data, ["stapro", "cznace"], "cate_id"
        )

        save_dataframe_to_csv(selected_data, output_file_path)
        save_dataframe_to_csv(categories, output_file_path2)
    except Exception as e:
        logging.error(f"Failed to process the data: {e}")
