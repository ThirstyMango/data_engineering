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

import logging
from datetime import datetime, timedelta
from typing import Dict, List

import library_extract as e
import library_transform as t
from airflow.decorators import dag, task, task_group
from airflow.hooks.postgres_hook import PostgresHook
from library_load import (DimExpensesCategoryQueries, DimRegionsQueries,
                          DimWasteCategoryQueries, DimYearsQueries,
                          FactExpensesQueries, FactWastePopulationQueries)

default_args = {
    "owner": "koupil",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}


@dag(
    dag_id="dag_etl",
    default_args=default_args,
    start_date=datetime(2024, 3, 25),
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
                html_content = e.fetch_html_content(url)
                table = e.extract_table(html_content)
                e.preview_table(table, num_rows=10)
                e.save_as_csv(table, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        @task
        def extract_population_data(urls: List[str]) -> str:

            output_file_path = "dataset_population.csv"

            try:
                data = e.create_header()

                for url in urls:
                    excel_content = e.fetch_xslx_content(url)
                    e.append_data(data, excel_content)

                e.save_as_csv2(data, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        @task
        def extract_waste_data(url: str) -> str:
            output_file_path = "dataset_waste.csv"

            try:
                file_content = e.fetch_csv_content(url)
                e.preview_csv_content(file_content, num_rows=10)
                e.save_as_csv3(file_content, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        @task
        def extract_expenses(url: str) -> str:
            output_file_path = "dataset_expenses.json"

            try:
                json_data = e.fetch_json_content(url)
                e.preview_json_content(json_data, num_rows=10)
                e.save_as_json(json_data, output_file_path)
                logging.info("File was successfully saved as " + output_file_path)
                return output_file_path
            except Exception:
                logging.error("Failed to download file content.")
                raise

        region_data_file = extract_region_data(
            url="https://cs.wikipedia.org/wiki/Kraje_v_Česku"
        )

        urls = [
            "https://csu.gov.cz/docs/107508/8d6a0ddd-2e7f-587c-def7-7aaffcbe6b26/1504101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/7cd8a795-35a2-2275-231f-e49818300ba0/1604101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/8c727482-0e43-b738-ac2a-a8b88e773383/1704101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/9f799d93-8b7c-3297-96b8-dd60899769bb/1804101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/37627ddc-ef45-bcd5-1633-9a8d828c97c9/1904101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/b2f68e40-40dc-a862-9b2d-14409aeb1f2f/2004101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/99d49312-3459-5111-a1a9-ee0c595ee5dc/2104101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/812c556e-1848-0e8c-c3ea-b9785aae2dcd/2204101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/6a814cc6-4cb4-cdac-2fcf-ca892c32a677/2304101.xlsx?version=1.0",
            "https://csu.gov.cz/docs/107508/cab2ae2d-353e-df47-ec66-11959eebce37/2404101.xlsx?version=1.1",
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
                dataframe = t.load_csv_to_dataframe(input_file_path)
                dataframe = t.add_surrogate_key(dataframe, "region_id")
                dataframe = t.project_columns(
                    dataframe, ["region_id", "Název kraje  (kraj)", "Rozloha  (km²)"]
                )
                dataframe = t.rename_columns(
                    dataframe,
                    {
                        "Název kraje  (kraj)": "region_name",
                        "Rozloha  (km²)": "region_area",
                    },
                )
                dataframe = t.format_numbers(dataframe, "region_area")
                t.save_dataframe_to_csv(dataframe, output_file_path)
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
                dataframe = t.load_csv_to_dataframe(input_file_path)

                dataframe = t.rename_columns(
                    dataframe,
                    {
                        "region": "region_ref",
                        "population": "population",
                        "year": "year",
                    },
                )
                dataframe = t.encode_region_names(dataframe, "region_ref")

                t.save_dataframe_to_csv(dataframe, output_file_path)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise

        @task(multiple_outputs=True)
        def transform_waste_dataset(input_file_path: str) -> Dict[str, str]:
            output_file_path = "tmp_waste.csv"
            output_file_path2 = "dim_waste_category.csv"

            try:
                dataframe = t.load_csv_to_dataframe(input_file_path)

                selected_data = t.select_rows(dataframe, "uzemi_cis", 100)
                selected_data = t.project_columns(
                    selected_data,
                    ["uzemi_txt", "stapro_txt", "cznace_txt", "hodnota", "rok"],
                )
                selected_data = t.rename_columns(
                    selected_data,
                    {
                        "uzemi_txt": "region_ref",
                        "stapro_txt": "stapro",
                        "cznace_txt": "cznace",
                        "hodnota": "waste_amount",
                        "rok": "year",
                    },
                )
                selected_data = t.encode_region_names2(selected_data, "region_ref")
                selected_data = t.filter_empty_values(selected_data, "waste_amount")
                selected_data, categories = t.normalize(
                    selected_data, ["stapro", "cznace"], "cate_id"
                )

                t.save_dataframe_to_csv(selected_data, output_file_path)
                t.save_dataframe_to_csv(categories, output_file_path2)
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
                dataframe = t.load_json_to_dataframe(input_file_path)

                dataframe = t.select_interesting_rows(dataframe)
                dataframe = t.project_columns(
                    dataframe,
                    ["hodnota", "ukazatel_txt", "ozp_txt", "uzemi_txt", "rok"],
                )
                dataframe = t.rename_columns(
                    dataframe,
                    {
                        "hodnota": "expenses_amount",
                        "ukazatel_txt": "ukazatel",
                        "ozp_txt": "ozp",
                        "uzemi_txt": "region_ref",
                        "rok": "year",
                    },
                )
                dataframe = t.encode_region_names2(dataframe, "region_ref")
                dataframe = t.filter_empty_values(dataframe, "expenses_amount")
                dataframe, categories = t.normalize(
                    dataframe, ["ukazatel", "ozp"], "cate_id"
                )

                t.save_dataframe_to_csv(dataframe, output_file_path)
                t.save_dataframe_to_csv(categories, output_file_path2)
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
                first_dataframe = t.load_csv_to_dataframe(input_file_path1)
                second_dataframe = t.load_csv_to_dataframe(input_file_path2)

                dataframe = t.join_dataframes(
                    first_dataframe, second_dataframe, ["region_ref", "year"], "inner"
                )
                dataframe = t.calculate_new_column_as_share(
                    dataframe, "waste_amount", "population", "waste_per_capita"
                )

                t.save_dataframe_to_csv(dataframe, output_file_path)
                return output_file_path
            except Exception as e:
                logging.error(f"Failed to process the data: {e}")
                raise

        @task
        def finalize(input_file_path: str, input_file_path2: str) -> str:
            output_file_path3 = "dim_years.csv"

            try:
                dataframe_expenses = t.load_csv_to_dataframe(input_file_path)
                dataframe_waste = t.load_csv_to_dataframe(input_file_path2)

                dataframe_years = t.find_all_years(dataframe_expenses, dataframe_waste)

                t.save_dataframe_to_csv(dataframe_years, output_file_path3)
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

        @task
        def drop_tables(datasets: Dict[str, str]) -> Dict[str, str]:
            drop_table(FactExpensesQueries.drop_table_query)
            drop_table(FactWastePopulationQueries.drop_table_query)
            drop_table(DimExpensesCategoryQueries.drop_table_query)
            drop_table(DimWasteCategoryQueries.drop_table_query)
            drop_table(DimYearsQueries.drop_table_query)
            drop_table(DimRegionsQueries.drop_table_query)
            return datasets

        @task
        def create_tables(datasets: Dict[str, str]) -> Dict[str, str]:
            create_table(DimRegionsQueries.create_table_query)
            create_table(DimYearsQueries.create_table_query)
            create_table(DimWasteCategoryQueries.create_table_query)
            create_table(DimExpensesCategoryQueries.create_table_query)
            create_table(FactWastePopulationQueries.create_table_query)
            create_table(FactExpensesQueries.create_table_query)
            return datasets

        @task
        def bulk_loading(datasets: Dict[str, str]) -> Dict[str, str]:
            insert_data("dim_regions", datasets["dim_region"])
            insert_data("dim_years", datasets["dim_years"])
            insert_data("dim_waste_category", datasets["dim_waste_category"])
            insert_data("dim_expenses_category", datasets["dim_expenses_category"])
            insert_data("fact_waste", datasets["fact_waste_population"])
            insert_data("fact_expenses", datasets["fact_expenses"])
            return datasets

        @task
        def alter_tables(datasets: Dict[str, str]):
            alter_table(DimRegionsQueries.alter_table_query)
            alter_table(DimYearsQueries.alter_table_query)
            alter_table(DimWasteCategoryQueries.alter_table_query)
            alter_table(DimExpensesCategoryQueries.alter_table_query)
            alter_table(FactWastePopulationQueries.alter_table_query)
            alter_table(FactExpensesQueries.alter_table_query)

        datasets = drop_tables(datasets)
        datasets = create_tables(datasets)
        datasets = bulk_loading(datasets)
        alter_tables(datasets)

    initial_datasets = extract()
    clean_datasets = transform(initial_datasets)
    load(clean_datasets)


dag_etl_regions = etl_regions()
