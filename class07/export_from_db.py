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

import pandas as pd
from sqlalchemy import create_engine
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s") 

def fetch_data_to_csv(engine_url: str, sql_query: str, output_file: str) -> None:
    """
    Fetch data from a SQL database using SQLAlchemy engine and save it as a CSV file.

    Args:
        engine_url (str): The SQLAlchemy engine URL.
        sql_query (str): The SQL query to execute.
        output_file (str): The path to the output CSV file.
    """
    try:
        # Create a SQLAlchemy engine
        engine = create_engine(engine_url)

        # Execute the SQL query and fetch the results into a pandas DataFrame
        df = pd.read_sql_query(sql_query, engine)

        # Save the DataFrame as a CSV file
        df.to_csv(output_file, index=False)
        
        # Dispose the engine
        engine.dispose()
    except Exception as e:
        logging.error(f"Error fetching data to CSV: {e}")

def main() -> None:
    """
    Main function to fetch data from the database and save it as a CSV file.
    """
    try:
        # Define the SQLAlchemy engine URL
        engine_url = 'postgresql://your_username:your_password@your_host:your_port/your_db_name'

        # Define the SQL query
        sql_query = '''
            SELECT year, population, waste_amount, waste_per_capita, region_name, region_area, region_id, stapro, cznace, cate_id 
            FROM "public".fact_waste 
            JOIN "public".dim_regions ON fact_waste.region_ref = dim_regions.region_id
            JOIN "public".dim_waste_category ON fact_waste.cate_ref = dim_waste_category.cate_id
        '''

        # Define the output CSV file path
        output_file = 'dataset.csv'

        # Fetch data from the database and save it as a CSV file
        fetch_data_to_csv(engine_url, sql_query, output_file)
    except Exception as e:
        logging.error(f"Error in main function: {e}")

if __name__ == "__main__":
    main()
