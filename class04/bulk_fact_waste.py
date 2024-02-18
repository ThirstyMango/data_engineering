import csv
import json
import logging
import sys
from typing import Any, Dict, List, Tuple

from psycopg2 import Error, connect
from psycopg2.extras import execute_values

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def read_config_file(config_file: str) -> Dict[str, Any]:
    """
    Read database connection parameters from a JSON configuration file.

    Args:
        config_file (str): Path to the JSON configuration file.

    Returns:
        dict: Dictionary containing database connection parameters.
    """
    try:
        with open(config_file, "r") as file:
            config = json.load(file)
    except FileNotFoundError:
        logging.error(f"Config file '{config_file}' not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading config file: {e}")
        raise
    return config


def read_waste_from_file(
    file_path: str,
) -> List[Tuple[int, float, int, int, int, float]]:
    """
    Read data from a CSV file.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        list: List of tuples containing the data.
    """
    data: List[Tuple[int, float, int, int, int, float]] = []
    try:
        with open(file_path, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                region_id = int(row[0])
                value = float(row[1])
                year = int(row[2])
                cate_id = int(row[3])
                population = int(row[4])
                waste_per_capita = float(row[5])
                data.append(
                    (region_id, value, year, cate_id, population, waste_per_capita)
                )
    except FileNotFoundError:
        logging.error(f"File '{file_path}' not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading data from file: {e}")
        raise
    return data


def create_table(
    conn_params: Dict[str, Any], drop_table_query: str, create_table_query: str
) -> None:
    """
    Create a table in the database.

    Args:
        conn_params (dict): Connection parameters for the database.
        drop_table_query (str): SQL query to drop the table if it already exists.
        create_table_query (str): SQL query to create the table.
    """
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()

        # Drop the table if it already exists
        cur.execute(drop_table_query)

        # Create the table
        cur.execute(create_table_query)
        conn.commit()
    except Error as e:
        logging.error(f"Error creating table: {e}")
        raise
    finally:
        cur.close()
        conn.close()


def insert_data(conn_params: Dict[str, Any], insert_query: str, data: List) -> None:
    """
    Insert data into the database.

    Args:
        conn_params (dict): Connection parameters for the database.
        insert_query (str): SQL query to insert data.
        data (list): List of tuples containing the data to insert.
    """
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()

        execute_values(cur, insert_query, data)
        conn.commit()
    except Error as e:
        logging.error(f"Error inserting data: {e}")
        raise
    finally:
        cur.close()
        conn.close()


def alter_table(conn_params: Dict[str, Any], alter_table_query: str) -> None:
    """
    Alter the table to add primary key constraints.

    Args:
        conn_params (dict): Connection parameters for the database.
        alter_table_query (str): SQL query to alter the table.
    """
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()

        cur.execute(alter_table_query)
        conn.commit()
    except Error as e:
        logging.error(f"Error altering table: {e}")
        raise
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <config_file> <dataset_file>")
        sys.exit(1)

    config_file = sys.argv[1]
    dataset_file = sys.argv[2]

    try:
        conn_params = read_config_file(config_file)

        drop_table_query = """
        DROP TABLE IF EXISTS fact_waste;
        """

        create_table_query = """
        CREATE TABLE fact_waste (
            region_id INTEGER,
            value FLOAT,
            year INTEGER,
            cate_id INTEGER,
            population INTEGER,
            waste_per_capita FLOAT
           )
        """

        insert_query = """
        INSERT INTO fact_waste (region_id, value, year, cate_id, population, waste_per_capita)
        VALUES %s
        """

        alter_table_query = """
        ALTER TABLE fact_waste
        ADD CONSTRAINT fact_waste_fk_regions FOREIGN KEY (region_id) REFERENCES dim_regions(id),
        ADD CONSTRAINT fact_waste_fk_years FOREIGN KEY (year) REFERENCES dim_years(year),
        ADD CONSTRAINT fact_waste_fk_categories FOREIGN KEY (cate_id) REFERENCES dim_waste_category(cate_id);
        """

        data = read_waste_from_file(dataset_file)

        create_table(conn_params, drop_table_query, create_table_query)

        insert_data(conn_params, insert_query, data)

        alter_table(conn_params, alter_table_query)

        logging.info("Data insertion and table alteration completed successfully.")
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
