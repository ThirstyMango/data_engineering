#!/bin/bash

# less efficient methods
# python3 single_dim_regions.py connection.json input/dim_regions.csv
# python3 bulk_with_ic_dim_regions.py connection.json input/dim_regions.csv

# efficient method
# python3 bulk_dim_regions.py connection.json input/dim_regions.csv

# load datasets to data warehouse
python3 bulk_all.py connection.json datasets.json