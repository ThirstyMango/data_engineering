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
        logging.error(f"Error loading file: {e}")
        raise


def join_dataframes(
    odpady: pd.DataFrame, obyvatele: pd.DataFrame, on: list, how: str
) -> pd.DataFrame:
    """
    Joins two pandas DataFrames based on specified columns and method.

    Args:
        odpady (pd.DataFrame): DataFrame representing waste data.
        obyvatele (pd.DataFrame): DataFrame representing population data.
        on (list): List of column names to join on.
        how (str): Method of join ('inner', 'outer', 'left', 'right').

    Returns:
        pd.DataFrame: Merged DataFrame.

    Raises:
        Exception: If joining data fails.
    """
    try:
        merged_df = pd.merge(odpady, obyvatele, on=on, how=how)
        return merged_df
    except Exception as e:
        logging.error(f"Error joining data: {e}")
        raise


def calculate_new_column_as_share(
    dataframe: pd.DataFrame, divident: str, divisor: str, fraction: str
) -> pd.DataFrame:
    """
    Calculates a new column in a pandas DataFrame as a share of two existing columns.

    Args:
        dataframe (pd.DataFrame): DataFrame to calculate the new column in.
        divident (str): Column name to be divided.
        divisor (str): Column name to divide by.
        fraction (str): Name of the new column to store the result.

    Returns:
        pd.DataFrame: DataFrame with the new column added.

    Raises:
        Exception: If calculation fails.
    """
    try:
        dataframe[fraction] = dataframe[divident] / dataframe[divisor]
        return dataframe
    except Exception as e:
        logging.error(f"Error calculating new column: {e}")
        raise


def save_dataframe_to_csv(dataframe: pd.DataFrame, file_path: str):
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
        logging.error(f"Error saving DataFrame to file: {e}")
        raise


if __name__ == "__main__":
    if len(sys.argv) != 4:
        logging.error(
            "Usage: python script.py <input_file_path1> <input_file_path2> <output_file_path>"
        )
        sys.exit(1)

    input_file_path1 = sys.argv[1]
    input_file_path2 = sys.argv[2]
    output_file_path = sys.argv[3]

    try:
        first_dataframe = load_csv_to_dataframe(input_file_path1)
        second_dataframe = load_csv_to_dataframe(input_file_path2)

        dataframe = join_dataframes(
            first_dataframe, second_dataframe, ["region_ref", "year"], "inner"
        )
        dataframe = calculate_new_column_as_share(
            dataframe, "waste_amount", "population", "waste_per_capita"
        )

        save_dataframe_to_csv(dataframe, output_file_path)
    except Exception as e:
        logging.error(f"Failed to process the data: {e}")
