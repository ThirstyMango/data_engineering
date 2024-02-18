

# less efficient methods
python3 single_dim_regions.py connection.json dim_regions.csv
python3 bulk_with_ic_dim_regions.py connection.json dim_regions.csv

# common dimensions
python3 bulk_dim_regions.py connection.json dim_regions.csv
python3 bulk_dim_years.py connection.json dim_years.csv

# waste dimension
python3 bulk_dim_waste_category.py connection.json dim_waste_category.csv

# waste fact
python3 bulk_fact_waste.py connection.json fact_waste_population.csv


# expenses dimension
python3 bulk_dim_expenses_category.py connection.json dim_expenses_category.csv

# expenses fact
python3 bulk_fact_expenses.py connection.json fact_expenses.csv