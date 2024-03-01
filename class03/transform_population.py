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
            """Hl. m.
Praha""": 1,
            "Středočeský": 2,
            "Jihočeský": 3,
            "Plzeňský": 4,
            "Karlovarský": 5,
            "Ústecký": 6,
            "Liberecký": 7,
            "Královéhradecký": 8,
            "Pardubický": 9,
            "Vysočina": 10,
            "Jihomoravský": 11,
            "Olomoucký": 12,
            "Moravskoslezský": 13,
            "Zlínský": 14,
        }

        dataframe[column_name] = dataframe[column_name].map(region_mapping)

        return dataframe
    except Exception as e:
        logging.error(f"Error replacing values in the {column_name} column: {e}")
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
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <input_file_path> <output_file_path>")
        sys.exit(1)

    input_file_path = sys.argv[1]
    output_file_path = sys.argv[2]

    try:
        dataframe = load_csv_to_dataframe(input_file_path)

        dataframe = rename_columns(
            dataframe,
            {"region": "region_ref", "population": "population", "year": "year"},
        )
        dataframe = encode_region_names(dataframe, "region_ref")

        save_dataframe_to_csv(dataframe, output_file_path)
    except Exception as e:
        logging.error(f"Failed to process the data: {e}")
