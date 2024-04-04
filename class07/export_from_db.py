import pandas as pd
from sqlalchemy import create_engine

# Create a SQLAlchemy engine
engine = create_engine('postgresql://your_username:your_password@your_host:your_port/your_db_name')

# Define the SQL query
sql_query = '''
    SELECT year, population, waste_amount, waste_per_capita, region_name, region_area, stapro, cznace 
    FROM "public".fact_waste 
    JOIN "public".dim_regions ON fact_waste.region_ref = dim_regions.region_id
    JOIN "public".dim_waste_category ON fact_waste.cate_ref = dim_waste_category.cate_id
'''

# Execute the SQL query and fetch the results into a pandas DataFrame
df = pd.read_sql_query(sql_query, engine)

# Save the DataFrame as a CSV file
df.to_csv('dataset.csv', index=False)

# Dispose the engine
engine.dispose()

