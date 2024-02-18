

python3 transform_regions.py dataset_regions.csv dim_regions.csv


python3 transform_waste.py dataset_waste.csv tmp_waste.csv dim_waste_category.csv


python3 transform_population.py dataset_population.csv tmp_population.csv

python3 join_waste_population.py tmp_waste.csv tmp_population.csv tmp_waste_population.csv


python3 transform_expenses.py dataset_expenses.json tmp_expenses.csv dim_expenses_category.csv


python3 transform_finalize.py tmp_expenses.csv tmp_waste_population.csv fact_expenses.csv fact_waste_population.csv dim_years.csv

rm tmp*.csv
rm dataset*.*