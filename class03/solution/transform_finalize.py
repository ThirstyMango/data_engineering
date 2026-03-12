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


def find_all_years(dataframe1: pd.DataFrame, dataframe2: pd.DataFrame) -> pd.DataFrame:
    """
    Finds all years in two DataFrames based on the 'year' column.

    Args:
        dataframe1 (pd.DataFrame): First DataFrame.
        dataframe2 (pd.DataFrame): Second DataFrame.

    Returns:
        pd.DataFrame: DataFrame containing all years.

    Raises:
        Exception: If finding all years fails.
    """
    try:
        common_years = pd.merge(dataframe1[["year"]], dataframe2[["year"]], how="outer")
        common_years.drop_duplicates(inplace=True)
        return common_years
    except Exception as e:
        logging.error(f"Error finding all values in the 'year' column: {e}")
        raise


def find_common_years(
    dataframe1: pd.DataFrame, dataframe2: pd.DataFrame
) -> pd.DataFrame:
    """
    Finds common years between two DataFrames based on the 'year' column.

    Args:
        dataframe1 (pd.DataFrame): First DataFrame.
        dataframe2 (pd.DataFrame): Second DataFrame.

    Returns:
        pd.DataFrame: DataFrame containing common years.

    Raises:
        Exception: If finding common years fails.
    """
    try:
        common_years = pd.merge(dataframe1[["year"]], dataframe2[["year"]], how="inner")
        common_years.drop_duplicates(inplace=True)
        return common_years
    except Exception as e:
        logging.error(f"Error finding common values in the 'year' column: {e}")
        raise


def filter_rows_by_common_years(
    dataframe: pd.DataFrame, common_years: pd.DataFrame
) -> pd.DataFrame:
    """
    Filters rows in a DataFrame based on common years.

    Args:
        dataframe (pd.DataFrame): DataFrame to be filtered.
        common_years (pd.DataFrame): DataFrame containing common years.

    Returns:
        pd.DataFrame: DataFrame with rows filtered by common years.

    Raises:
        Exception: If filtering rows by common years fails.
    """
    try:
        filtered_rows = dataframe[dataframe["year"].isin(common_years["year"])]
        return filtered_rows
    except Exception as e:
        logging.error(f"Error filtering rows by common years in the 'year' column: {e}")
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
    if len(sys.argv) != 6:
        logging.error(
            "Usage: python script.py <input_file_path1> <input_file_path2> <output_file_path1> <output_file_path2> <output_file_path3>"
        )
        sys.exit(1)

    input_file_path = sys.argv[1]
    input_file_path2 = sys.argv[2]
    output_file_path = sys.argv[3]
    output_file_path2 = sys.argv[4]
    output_file_path3 = sys.argv[5]

    try:
        dataframe_expenses = load_csv_to_dataframe(input_file_path)
        dataframe_waste = load_csv_to_dataframe(input_file_path2)

        dataframe_years = find_all_years(dataframe_expenses, dataframe_waste)

        # dataframe_years = find_common_years(dataframe_expenses, dataframe_waste)
        # dataframe_expenses = filter_rows_by_common_years(
        #    dataframe_expenses, dataframe_years
        # )
        # dataframe_waste = filter_rows_by_common_years(dataframe_waste, dataframe_years)

        save_dataframe_to_csv(dataframe_expenses, output_file_path)
        save_dataframe_to_csv(dataframe_waste, output_file_path2)
        save_dataframe_to_csv(dataframe_years, output_file_path3)
    except Exception as e:
        logging.error(f"Failed to save DataFrames to CSV files: {e}")
        sys.exit(1)
