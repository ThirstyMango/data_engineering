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
from typing import Any, Dict

import pandas as pd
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


def read_data_from_file(file_path: str) -> pd.DataFrame:
    """
    Read data from a CSV file using Pandas.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        pd.DataFrame: DataFrame containing the data.
    """
    try:
        data_df = pd.read_csv(file_path, dtype=str)
    except FileNotFoundError:
        logging.error(f"File '{file_path}' not found.")
        raise
    except Exception as e:
        logging.error(f"An error occurred while reading data from file: {e}")
        raise
    return data_df


def insert_data(
    conn_params: Dict[str, Any], insert_query: str, data_df: pd.DataFrame
) -> None:
    """
    Insert data into the database.

    Args:
        conn_params (dict): Connection parameters for the database.
        insert_query (str): SQL query to insert data.
        data_df (pd.DataFrame): DataFrame containing the data to insert.
    """
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()

        execute_values(cur, insert_query, data_df.to_numpy())

        conn.commit()
    except Error as e:
        logging.error(f"Error inserting data: {e}")
        raise
    finally:
        cur.close()
        conn.close()


def execute_ddl(conn_params: Dict[str, Any], ddl_statement: str) -> None:
    """
    Create, drop or alter the table.

    Args:
        conn_params (dict): Connection parameters for the database.
        ddl_statement (str): SQL query to create, drop or alter the table.
    """
    try:
        conn = connect(**conn_params)
        cur = conn.cursor()

        cur.execute(ddl_statement)
        conn.commit()
    except Error as e:
        logging.error(f"Error altering table: {e}")
        raise
    finally:
        cur.close()
        conn.close()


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

    insert_query = """
    INSERT INTO dim_regions (region_id, region_name, region_area)
    VALUES %s;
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

    insert_query = """
    INSERT INTO dim_years (year)
    VALUES %s;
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

    insert_query = """
    INSERT INTO dim_waste_category (stapro, cznace, cate_id)
    VALUES %s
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

    insert_query = """
    INSERT INTO dim_expenses_category (ukazatel, ozp, cate_id)
    VALUES %s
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

    insert_query = """
    INSERT INTO fact_waste (region_ref, waste_amount, year, cate_ref, population, waste_per_capita)
    VALUES %s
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

    insert_query = """
    INSERT INTO fact_expenses (expenses_amount, region_ref, year, cate_ref)
    VALUES %s
    """

    alter_table_query = """
    ALTER TABLE fact_waste
    ADD CONSTRAINT fact_expenses_fk_regions FOREIGN KEY (region_ref) REFERENCES dim_regions(region_id),
    ADD CONSTRAINT fact_expenses_fk_years FOREIGN KEY (year) REFERENCES dim_years(year),
    ADD CONSTRAINT fact_expenses_fk_categories FOREIGN KEY (cate_ref) REFERENCES dim_expenses_category(cate_id);
    """


if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <config_file> <dataset_file>")
        sys.exit(1)

    config_file = sys.argv[1]
    dataset_file = sys.argv[2]

    try:
        conn_params = read_config_file(config_file)
        datasets = read_config_file(dataset_file)

        # Drop tables if exist
        execute_ddl(conn_params, FactExpensesQueries.drop_table_query)
        execute_ddl(conn_params, FactWastePopulationQueries.drop_table_query)
        execute_ddl(conn_params, DimExpensesCategoryQueries.drop_table_query)
        execute_ddl(conn_params, DimWasteCategoryQueries.drop_table_query)
        execute_ddl(conn_params, DimYearsQueries.drop_table_query)
        execute_ddl(conn_params, DimRegionsQueries.drop_table_query)

        # (Re)create empty tables
        execute_ddl(conn_params, DimRegionsQueries.create_table_query)
        execute_ddl(conn_params, DimYearsQueries.create_table_query)
        execute_ddl(conn_params, DimWasteCategoryQueries.create_table_query)
        execute_ddl(conn_params, DimExpensesCategoryQueries.create_table_query)
        execute_ddl(conn_params, FactWastePopulationQueries.create_table_query)
        execute_ddl(conn_params, FactExpensesQueries.create_table_query)

        # Insert data
        data_dim_regions = read_data_from_file(datasets["dim_regions"])
        insert_data(conn_params, DimRegionsQueries.insert_query, data_dim_regions)

        data_dim_years = read_data_from_file(datasets["dim_years"])
        insert_data(conn_params, DimYearsQueries.insert_query, data_dim_years)

        data_dim_waste_category = read_data_from_file(datasets["dim_waste_category"])
        insert_data(
            conn_params, DimWasteCategoryQueries.insert_query, data_dim_waste_category
        )

        data_dim_expenses_category = read_data_from_file(
            datasets["dim_expenses_category"]
        )
        insert_data(
            conn_params,
            DimExpensesCategoryQueries.insert_query,
            data_dim_expenses_category,
        )

        data_fact_waste_population = read_data_from_file(
            datasets["fact_waste_population"]
        )
        insert_data(
            conn_params,
            FactWastePopulationQueries.insert_query,
            data_fact_waste_population,
        )

        data_fact_expenses = read_data_from_file(datasets["fact_expenses"])
        insert_data(conn_params, FactExpensesQueries.insert_query, data_fact_expenses)

        # Alter tables to apply integrity constraints
        execute_ddl(conn_params, DimRegionsQueries.alter_table_query)
        execute_ddl(conn_params, DimYearsQueries.alter_table_query)
        execute_ddl(conn_params, DimWasteCategoryQueries.alter_table_query)
        execute_ddl(conn_params, DimExpensesCategoryQueries.alter_table_query)
        execute_ddl(conn_params, FactWastePopulationQueries.alter_table_query)
        execute_ddl(conn_params, FactExpensesQueries.alter_table_query)

        logging.info("Data insertion and table alteration completed successfully.")
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
