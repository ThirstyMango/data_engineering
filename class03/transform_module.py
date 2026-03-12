import logging
import pandas as pd
from pandas import isna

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

def add_foreign_key(dataframe: pd.DataFrame, col_name: str, value_id_map: dict, key_name: str) -> pd.DataFrame:
    """
    Adds a foreign key to a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to which the key should be added.
        col_name (str): A column name the unique key refers to.
        value_id_map: A map of the value in col_name to its unique key.
        key_name: A name for the key column.

    Returns:
        pd.DataFrame: DataFrame with the added foreign key.

    Raises:
        Exception: If adding the foreign key fails.
    """

    try:
        dataframe[key_name] = dataframe[col_name].map(value_id_map)
        return dataframe

    except Exception as e:
        logging.error(f'An error occurred while adding a foreign key: {e}')

def add_surrogate_key(dataframe: pd.DataFrame, col_names: list[str], ident_name: str) -> pd.DataFrame:
    """
    Adds a surrogate key to a pandas DataFrame.

    Args:
        dataframe (pd.DataFrame): DataFrame to which the key should be added.
        col_names (listr[str]): Name of the categorical columns to generate the identifier from.
        ident_name (str): Name of the identifier.

    Returns:
        pd.DataFrame: DataFrame with the added surrogate key.

    Raises:
        Exception: If adding the key fails.
    """
    try:
        ids = dataframe.set_index(col_names).index.factorize()[0] + 1
        dataframe.insert(loc = 0, column = ident_name, value = ids)
        return dataframe

    except Exception as e:
        logging.error(f"Error adding surrogate key: {e}")
        raise

def select_rows(dataframe: pd.DataFrame, col_name: str, col_value: str | float | int) -> pd.DataFrame:
    """
        Select just the rows with a specific value in a columns.

        Args:
             dataframe (pd.Dataframe): Dataframe from which to select the columns.
             col_name (str): Name of the column based on which we will filter.
             col_value (str | float | int): Value the column value has to match.

        Returns:
            pd.DataFrame: DataFrame with the filtered rows.

        Raises:
            Exception: If filtering fails.
    """

    try:
        dataframe = dataframe[dataframe[col_name] == col_value]
        return dataframe

    except Exception as e:
        logging.error(f'Error while filtering the dataframe: {e}')
        raise

def deduplicate(dataframe: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    """
        Removes duplicate rows based on chosen columns (e.i. two columns are duplicates iff all columns in cols have the same value).

    Args:
        dataframe (pd.Dataframe): Dataframe to remove duplicate rows from.
        cols (list[str]): Names of the columns based on which the rows will be deduplicated.

    Returns:
        pd.Dataframe: The input dataframe with removed duplicates.

    Raises:
        An error in case the process of removing duplicates was not successful.

    """
    try:
        dataframe = dataframe.drop_duplicates(subset = cols).apply(lambda x: x)
        return dataframe

    except Exception as e:
        logging.error(f'Failed to remove duplicates: {e}.')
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
        logging.error(f"Error projecting columns: {e}")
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
        return dataframe.rename(columns=column_names)
    except Exception as e:
        logging.error(f"Error renaming columns: {e}")
        raise

def to_integer(dataframe: pd.DataFrame, column: str) -> pd.DataFrame:
    try:
        dataframe[column] = dataframe[column].astype(int)
        return dataframe

    except Exception as e:
        logging.error(f'An error occurred while casting to integer: {e}')

def remove_na(dataframe: pd.DataFrame, col_names: list[str]) -> pd.DataFrame:
    try:
        dataframe = dataframe.dropna(subset = col_names)
        return dataframe

    except Exception as e:
        logging.error(f'An error occurred while removing duplicates: {e}')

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
        dataframe[column] = pd.to_numeric(dataframe[column])
        return dataframe
    except Exception as e:
        logging.error(f"Error formatting numbers: {e}")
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

