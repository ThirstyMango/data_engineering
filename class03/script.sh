#!/bin/bash

mkdir output

python3 transform_regions.py input/dataset_regions.csv output/dim_regions.csv

python3 transform_waste.py input/dataset_waste.csv output/tmp_waste.csv output/dim_waste_category.csv

python3 transform_population.py input/dataset_population.csv output/tmp_population.csv

python3 join_waste_population.py output/tmp_waste.csv output/tmp_population.csv output/tmp_waste_population.csv

python3 transform_expenses.py input/dataset_expenses.json output/tmp_expenses.csv output/dim_expenses_category.csv

python3 transform_finalize.py output/tmp_expenses.csv output/tmp_waste_population.csv output/fact_expenses.csv output/fact_waste_population.csv output/dim_years.csv

rm output/tmp*.csv
#rm dataset*.*