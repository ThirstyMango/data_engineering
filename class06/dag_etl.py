import csv
import json
import logging
from datetime import datetime, timedelta
from io import BytesIO
from typing import Any, Dict, List

import pandas as pd
import requests
from airflow.decorators import dag, task, task_group
from airflow.hooks.postgres_hook import PostgresHook
from lxml import html


def fetch_html_content(url: str) -> html.HtmlElement:
    """
    Fetch HTML content from a URL.

    Args:
        url (str): The URL to fetch HTML content from.

    Returns:
        html.HtmlElement: The parsed HTML content.

    Raises:
        requests.exceptions.RequestException: If an error occurs while fetching the URL.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad responses
        html_content: bytes = response.content
        return html.fromstring(html_content)
    except requests.exceptions.RequestException as ex:
        logging.error(f"Error fetching URL: {ex}")
        raise


def extract_table(tree: html.HtmlElement) -> List[List[str]]:
    """
    Extract table data from HTML content.

    Args:
        tree (html.HtmlElement): The parsed HTML content.

    Returns:
        List[List[str]]: The extracted table data as a list of lists.

    Raises:
        IndexError: If an index error occurs while extracting table data.
    """
    try:
        tables = tree.xpath("//table")
        rows = tables[0].xpath(".//tr")
        table_data = []
        for row in rows[:15]:
            data = [td.text_content().strip() for td in row.xpath(".//th | .//td")]
            table_data.append(data)
        return table_data
    except IndexError as ex:
        logging.error(f"IndexError: {ex}")
        raise


def preview_table(table: List[List[str]], num_rows: int = 10) -> None:
    """
    Preview the content of a table.

    Args:
        table (List[List[str]]): The table data as a list of lists.
        num_rows (int, optional): Number of rows to preview. Defaults to 10.

    Raises:
        Exception: If an unexpected error occurs while previewing the table.
    """
    try:
        logging.info(f"Preview of the first {num_rows} rows of the table:")
        for row in table[:num_rows]:
            logging.info(row)
    except Exception as ex:
        logging.error(f"An unexpected error occurred while previewing the table: {ex}")


def save_as_csv(data: List[List[str]], filename: str) -> None:
    """
    Save table data as CSV.

    Args:
        data (List[List[str]]): The table data as a list of lists.
        filename (str): The name of the CSV file to save.

    Raises:
        Exception: If an unexpected error occurs while saving the data to CSV.
    """
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            for row in data:
                writer.writerow(row)
    except Exception as ex:
        logging.error(f"An unexpected error occurred: {ex}")
        raise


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


def save_as_csv2(data: Dict[str, List[Any]], output_file: str) -> None:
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


def save_as_csv3(data: bytes, filename: str) -> None:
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


class DimRegionsQueries:
    """
    Contains SQL queries related to the dim_regions table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_regions;
    """

    create_table_query = """
    CREATE TABLE dim_regions (
        region_id INTEGER,
        region_name VARCHAR(255),
        region_area FLOAT
    );
    """

    alter_table_query = """
    ALTER TABLE dim_regions
    ADD CONSTRAINT dim_regions_pk PRIMARY KEY (region_id);
    """


class DimYearsQueries:
    """
    Contains SQL queries related to the dim_years table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_years;
    """

    create_table_query = """
    CREATE TABLE dim_years (
        year INTEGER
    );
    """

    alter_table_query = """
    ALTER TABLE dim_years
    ADD CONSTRAINT dim_years_pk PRIMARY KEY (year);
    """


class DimWasteCategoryQueries:
    """
    Contains SQL queries related to the dim_waste_category table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_waste_category;
    """

    create_table_query = """
    CREATE TABLE dim_waste_category (
        cate_id INTEGER,
        stapro VARCHAR(255),
        cznace VARCHAR(255)
    );
    """

    alter_table_query = """
    ALTER TABLE dim_waste_category
    ADD CONSTRAINT dim_waste_category_pk PRIMARY KEY (cate_id);
    """


class DimExpensesCategoryQueries:
    """
    Contains SQL queries related to the dim_expenses_category table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS dim_expenses_category;
    """

    create_table_query = """
    CREATE TABLE dim_expenses_category (
        cate_id INTEGER,
        ukazatel VARCHAR(255),
        ozp VARCHAR(255)
    )
    """

    alter_table_query = """
    ALTER TABLE dim_expenses_category
    ADD CONSTRAINT dim_expenses_category_pk PRIMARY KEY (cate_id);
    """


class FactWastePopulationQueries:
    """
    Contains SQL queries related to the fact_waste table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS fact_waste;
    """

    create_table_query = """
    CREATE TABLE fact_waste (
        region_ref INTEGER,
        year INTEGER,
        cate_ref INTEGER,
        population FLOAT,
        waste_amount FLOAT,
        waste_per_capita FLOAT
       )
    """

    alter_table_query = """
    ALTER TABLE fact_waste
    ADD CONSTRAINT fact_waste_fk_regions FOREIGN KEY (region_ref) REFERENCES dim_regions(region_id),
    ADD CONSTRAINT fact_waste_fk_years FOREIGN KEY (year) REFERENCES dim_years(year),
    ADD CONSTRAINT fact_waste_fk_categories FOREIGN KEY (cate_ref) REFERENCES dim_waste_category(cate_id);
    """


class FactExpensesQueries:
    """
    Contains SQL queries related to the fact_expenses table.
    """

    drop_table_query = """
    DROP TABLE IF EXISTS fact_expenses;
    """

    create_table_query = """
    CREATE TABLE fact_expenses (
        region_ref INTEGER,
        year INTEGER,
        cate_ref INTEGER,
        expenses_amount FLOAT
    );
    """

    alter_table_query = """
    ALTER TABLE fact_expenses
    ADD CONSTRAINT fact_expenses_fk_regions FOREIGN KEY (region_ref) REFERENCES dim_regions(region_id),
    ADD CONSTRAINT fact_expenses_fk_years FOREIGN KEY (year) REFERENCES dim_years(year),
    ADD CONSTRAINT fact_expenses_fk_categories FOREIGN KEY (cate_ref) REFERENCES dim_expenses_category(cate_id);
    """


default_args = {"owner": "koupil", "retries": 3, "retry_delay": timedelta(minutes=5)}


@dag(
    dag_id="dag_etl_v16",
    default_args=default_args,
    start_date=datetime(2024, 3, 21),
    schedule_interval="@daily",
    catchup=False,
)
def etl_regions():
    @task_group(group_id="extract")
    def extract() -> Dict[str, str]:
        @task()
        def extract_region_data(url: str) -> str:
            try:
                output_file_path = "dataset_regions.csv"
                html_content = fetch_html_content(url)
                table = extract_table(html_content)
                preview_table(table, num_rows=10)
                save_as_csv(table, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        @task
        def extract_population_data(urls: List[str]) -> str:

            output_file_path = "dataset_population.csv"

            try:
                data = create_header()

                for url in urls:
                    excel_content = fetch_xslx_content(url)
                    append_data(data, excel_content)

                save_as_csv2(data, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        @task
        def extract_waste_data(url: str) -> str:
            output_file_path = "dataset_waste.csv"

            try:
                file_content = fetch_csv_content(url)
                preview_csv_content(file_content, num_rows=10)
                save_as_csv3(file_content, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        @task
        def extract_expenses(url: str) -> str:
            output_file_path = "dataset_expenses.json"

            try:
                json_data = fetch_json_content(url)
                preview_json_content(json_data, num_rows=10)
                save_as_json(json_data, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        region_data_file = extract_region_data(
            url="https://cs.wikipedia.org/wiki/Kraje_v_Česku"
        )

        urls = [
            "https://www.czso.cz/documents/10180/20549019/1504101.xlsx/013dd504-4f1d-455e-90b9-b51cbd2ee6a3?version=1.3",
            "https://www.czso.cz/documents/10180/32906856/1604101.xlsx/1b3e6a67-f183-455f-84a2-bfb32f4d527d?version=1.2",
            "https://www.czso.cz/documents/10180/46120827/1704101.xlsx/c695bd78-0538-498e-bd0c-2d1329e0673e?version=1.3",
            "https://www.czso.cz/documents/10180/61165702/1804101.xlsx/4f758002-78a6-4eba-be69-ae6277f376ad?version=1.5",
            "https://www.czso.cz/documents/10180/91195091/1904101.xlsx/77352eb9-2d15-4c73-b48c-9045236acde0?version=1.3",
            "https://www.czso.cz/documents/10180/122245259/2004101.xlsx/e16c2895-cb69-44cc-ac91-fb7b7ee75d0c?version=1.5",
            "https://www.czso.cz/documents/10180/141845536/2104101.xlsx/93cb3e4c-0f2c-4de4-8a97-3c6116113de6?version=1.7",
            "https://www.czso.cz/documents/10180/164986141/2204101.xlsx/43b4ff20-55ce-4423-bb6a-c965c682e491?version=1.3",
            "https://www.czso.cz/documents/10180/190876467/2304101.xlsx/c8f1d7b9-6cd3-4c71-bcb7-0dc3f6e5bc9a?version=1.1",
        ]
        population_data_file = extract_population_data(urls)
        waste_data_file = extract_waste_data(
            "https://www.czso.cz/documents/62353418/118474244/280040-19data112919.csv"
        )
        expenses_data_file = extract_expenses(
            "https://www.ksi.mff.cuni.cz/~koupil/232-NDBI046/class02/dataset_expenses.json"
        )

        return {
            "region_data_file": region_data_file,
            "population_data_file": population_data_file,
            "waste_data_file": waste_data_file,
            "expenses_data_file": expenses_data_file,
        }

    @task_group(group_id="transform")
    def transform(datasets: Dict[str, str]):
        @task()
        def transform_region_dataset(input_file_path: str) -> str:
            output_file_path = "TODO.CSV"

            try:
                dataframe = load_csv_to_dataframe(input_file_path)
                dataframe = add_surrogate_key(dataframe, "region_id")
                dataframe = project_columns(
                    dataframe, ["region_id", "Název kraje  (kraj)", "Rozloha  (km²)"]
                )
                dataframe = rename_columns(
                    dataframe,
                    {
                        "Název kraje  (kraj)": "region_name",
                        "Rozloha  (km²)": "region_area",
                    },
                )
                dataframe = format_numbers(dataframe, "region_area")
                save_dataframe_to_csv(dataframe, output_file_path)
                logging.info(
                    "Transformed dataset was successfully saved as " + output_file_path
                )
                return output_file_path
            except Exception as ex:
                logging.error(f"Failed to process the data: {ex}")
                raise

        @task
        def transform_population_dataset(input_file_path: str) -> str:
            output_file_path = "TODO_POPULATION_DATASET.csv"

            try:
                dataframe = load_csv_to_dataframe(input_file_path)

                dataframe = rename_columns(
                    dataframe,
                    {
                        "region": "region_ref",
                        "population": "population",
                        "year": "year",
                    },
                )
                dataframe = encode_region_names(dataframe, "region_ref")

                save_dataframe_to_csv(dataframe, output_file_path)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise

        @task(multiple_outputs=True)
        def transform_waste_dataset(input_file_path: str) -> Dict[str, str]:
            output_file_path = "tmp_waste.csv"
            output_file_path2 = "dim_waste_category.csv"

            try:
                dataframe = load_csv_to_dataframe(input_file_path)

                selected_data = select_rows(dataframe, "uzemi_cis", 100)
                selected_data = project_columns(
                    selected_data,
                    ["uzemi_txt", "stapro_txt", "cznace_txt", "hodnota", "rok"],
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
                selected_data = encode_region_names2(selected_data, "region_ref")
                selected_data = filter_empty_values(selected_data, "waste_amount")
                selected_data, categories = normalize(
                    selected_data, ["stapro", "cznace"], "cate_id"
                )

                save_dataframe_to_csv(selected_data, output_file_path)
                save_dataframe_to_csv(categories, output_file_path2)
                return {
                    "tmp_waste": output_file_path,
                    "dim_waste_category": output_file_path2,
                }
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise

        @task(multiple_outputs=True)
        def transform_expenses(input_file_path: str) -> Dict[str, str]:
            output_file_path = "tmp_expenses.csv"
            output_file_path2 = "dim_expenses_category.csv"

            try:
                dataframe = load_json_to_dataframe(input_file_path)

                dataframe = select_interesting_rows(dataframe)
                dataframe = project_columns(
                    dataframe,
                    ["hodnota", "ukazatel_txt", "ozp_txt", "uzemi_txt", "rok"],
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
                dataframe = encode_region_names2(dataframe, "region_ref")
                dataframe = filter_empty_values(dataframe, "expenses_amount")
                dataframe, categories = normalize(
                    dataframe, ["ukazatel", "ozp"], "cate_id"
                )

                save_dataframe_to_csv(dataframe, output_file_path)
                save_dataframe_to_csv(categories, output_file_path2)
                return {
                    "tmp_expenses": output_file_path,
                    "dim_expenses_category": output_file_path2,
                }
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise

        @task
        def join_waste_population(input_file_path1: str, input_file_path2: str) -> str:
            output_file_path = "waste_populationTODO.csv"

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
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise

        @task
        def finalize(input_file_path: str, input_file_path2: str) -> str:
            output_file_path3 = "dim_years.csv"

            try:
                dataframe_expenses = load_csv_to_dataframe(input_file_path)
                dataframe_waste = load_csv_to_dataframe(input_file_path2)

                dataframe_years = find_all_years(dataframe_expenses, dataframe_waste)

                save_dataframe_to_csv(dataframe_years, output_file_path3)
                return output_file_path3
            except Exception as e:
                logging.error(f"Failed to save DataFrames to CSV files: {e}")
                raise

        dim_region = transform_region_dataset(datasets["region_data_file"])
        population_data = transform_population_dataset(datasets["population_data_file"])
        waste_datasets = transform_waste_dataset(datasets["waste_data_file"])
        waste_data = waste_datasets["tmp_waste"]
        dim_waste_category = waste_datasets["dim_waste_category"]
        expenses_datasets = transform_expenses(datasets["expenses_data_file"])
        fact_expenses = expenses_datasets["tmp_expenses"]
        dim_expenses_category = expenses_datasets["dim_expenses_category"]

        fact_waste_population = join_waste_population(waste_data, population_data)
        dim_years = finalize(fact_expenses, fact_waste_population)

        return {
            "dim_region": dim_region,
            "dim_years": dim_years,
            "dim_waste_category": dim_waste_category,
            "dim_expenses_category": dim_expenses_category,
            "fact_waste_population": fact_waste_population,
            "fact_expenses": fact_expenses,
        }

    @task_group(group_id="load")
    def load(datasets: Dict[str, str]):
        def drop_table(ddl_statement: str) -> None:
            hook = PostgresHook(postgres_conn_id="postgres_webik")
            hook.run(ddl_statement)

        def create_table(ddl_statement: str) -> None:
            hook = PostgresHook(postgres_conn_id="postgres_webik")
            hook.run(ddl_statement)

        def alter_table(ddl_statement: str) -> None:
            hook = PostgresHook(postgres_conn_id="postgres_webik")
            hook.run(ddl_statement)

        def insert_data(table_name: str, file_path: str) -> None:
            try:
                hook = PostgresHook(postgres_conn_id="postgres_webik")

                with open(file_path, "r") as f:
                    columns = f.readline().strip().split(",")
                    # Assuming first line contains column names
                    copy_sql = f"COPY {table_name} ({', '.join(columns)}) FROM STDIN WITH CSV HEADER"
                    hook.copy_expert(copy_sql, f.name)
            except FileNotFoundError:
                logging.error(f"File '{file_path}' not found.")
                raise
            except Exception as e:
                logging.error(f"An error occurred while reading data from file: {e}")
                raise

        def drop_fact_tables():
            drop_table(FactExpensesQueries.drop_table_query)
            drop_table(FactWastePopulationQueries.drop_table_query)

        def drop_dim_tables():
            drop_table(DimExpensesCategoryQueries.drop_table_query)
            drop_table(DimWasteCategoryQueries.drop_table_query)
            drop_table(DimYearsQueries.drop_table_query)
            drop_table(DimRegionsQueries.drop_table_query)

        @task
        def drop_tables(datasets: Dict[str, str]) -> bool:
            drop_fact_tables()
            drop_dim_tables()
            return True

        @task
        def create_tables(drop_finished: bool) -> bool:
            create_table(DimRegionsQueries.create_table_query)
            create_table(DimYearsQueries.create_table_query)
            create_table(DimWasteCategoryQueries.create_table_query)
            create_table(DimExpensesCategoryQueries.create_table_query)
            create_table(FactWastePopulationQueries.create_table_query)
            create_table(FactExpensesQueries.create_table_query)
            return True

        @task
        def bulk_loading(datasets: Dict[str, str], create_finished: bool) -> bool:
            insert_data("dim_regions", datasets["dim_region"])
            insert_data("dim_years", datasets["dim_years"])
            insert_data("dim_waste_category", datasets["dim_waste_category"])
            insert_data("dim_expenses_category", datasets["dim_expenses_category"])
            insert_data("fact_waste", datasets["fact_waste_population"])
            insert_data("fact_expenses", datasets["fact_expenses"])
            return True

        @task
        def alter_tables(bulk_finished: bool):
            alter_table(DimRegionsQueries.alter_table_query)
            alter_table(DimYearsQueries.alter_table_query)
            alter_table(DimWasteCategoryQueries.alter_table_query)
            alter_table(DimExpensesCategoryQueries.alter_table_query)
            alter_table(FactWastePopulationQueries.alter_table_query)
            alter_table(FactExpensesQueries.alter_table_query)

        result = drop_tables(datasets)
        result = create_tables(result)
        result = bulk_loading(datasets, result)
        alter_tables(result)

    initial_datasets = extract()
    clean_datasets = transform(initial_datasets)
    load(clean_datasets)


dag_etl_regions = etl_regions()
