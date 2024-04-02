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

import pandas as pd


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
    except Exception as ex:
        logging.error(f"Error loading CSV file: {ex}")
        raise


def add_surrogate_key(dataframe: pd.DataFrame, ident_name: str) -> pd.DataFrame:
    """
    Adds a surrogate key to a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to which the key should be added.
        ident_name (str): Name of the column for the surrogate key.

    Returns:
        pd.DataFrame: DataFrame with the added surrogate key.

    Raises:
        Exception: If adding the key fails.
    """
    try:
        dataframe[ident_name] = range(1, len(dataframe) + 1)
        return dataframe
    except Exception as ex:
        logging.error(f"Error adding surrogate key: {ex}")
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
    except Exception as ex:
        logging.error(f"Error projecting columns: {ex}")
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
    except Exception as ex:
        logging.error(f"Error renaming columns: {ex}")
        raise


def format_numbers(dataframe: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    Formats numbers in a column of a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame in which numbers should be formatted.
        column (str): Name of the column with numbers.

    Returns:
        pd.DataFrame: DataFrame with formatted numbers.

    Raises:
        Exception: If formatting numbers fails.
    """
    try:
        dataframe[column] = (
            dataframe[column].str.replace(r"\s+", "", regex=True).str.replace(",", ".")
        )
        return dataframe
    except Exception as ex:
        logging.error(f"Error formatting numbers: {ex}")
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
    except Exception as ex:
        logging.error(f"Failed to save the result to CSV file: {ex}")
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


def encode_region_names2(dataframe: pd.DataFrame, column_name: str) -> pd.DataFrame:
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
        filtered_rows = dataframe[
            pd.to_numeric(dataframe[column_name], errors="coerce").notnull()
        ]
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
