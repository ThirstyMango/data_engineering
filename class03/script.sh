

python3 transform_regions.py input_kraje.csv output_regions.csv


python3 transform_waste.py input_odpady.csv tmp_waste.csv dim_waste_category.csv


python3 join_waste_population.py tmp_waste.csv tmp_population.csv tmp_waste_x_population.csv


python3 transform_expenses.py input_naklady.json tmp_expenses.csv dim_expenses_category.csv



python3 transform_finalize.py tmp_expenses.csv tmp_waste_x_population.csv fact_expenses.csv fact_waste_x_population.csv dim_years.csv
