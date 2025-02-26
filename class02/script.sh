#!/bin/bash

python3 extract_waste_csv.py python3 extract_waste_csv.py \
  https://csu.gov.cz/docs/107508/159ff6ce-9418-dcef-959b-d55579e332dc/280040-19data112919.csv dataset_waste.csv dataset_waste.csv

python3 extract_expenses_json.py https://www.ksi.mff.cuni.cz/~koupil/232-NDBI046/class02/dataset_expenses.json dataset_expenses.json

python3 extract_regions_xml.py https://cs.wikipedia.org/wiki/Kraje_v_Česku dataset_regions.csv

python3 extract_population_excel.py urls.txt dataset_population.csv
