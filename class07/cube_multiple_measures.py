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

import sys
import pandas as pd
import logging
from rdflib import Graph, BNode, Literal, Namespace
from rdflib.namespace import RDF, QB, XSD, SKOS, DCTERMS, OWL

# Set up logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

NS = Namespace("https://ndbi046.pavel.koupil/ontology#")
NSR = Namespace("https://ndbi046.pavel.koupil/resources/")
RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#")

def load_csv_file_as_object(file_path: str) -> pd.DataFrame:
    """
    Loads a CSV file as a Pandas DataFrame.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: The loaded CSV data as a DataFrame.
    """
    result = pd.read_csv(file_path, low_memory=False)
    return result

def as_data_cube(data: pd.DataFrame) -> Graph:
    """
    Converts a DataFrame into a RDF Data Cube representation.

    Args:
        data (pd.DataFrame): The input DataFrame containing the data.

    Returns:
        rdflib.Graph: The RDF graph representing the Data Cube.
    """
    result = Graph()

    # Bind namespaces to prefixes
    result.bind("ndbi", NS)
    result.bind("ndbi-r", NSR)
    result.bind("rdfs", RDFS)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)
    result.bind("owl", OWL)

    dimensions, dimension_attributes = create_dimensions(result)
    measures = create_measures(result)
    structure = create_structure(result, dimensions, dimension_attributes, measures)
    dataset = create_dataset(result, structure)
    create_observations(result, dataset, data)

    return result

def create_dimensions(collector: Graph) -> tuple:
    """
    Creates dimensions in the RDF graph.

    Args:
        collector (rdflib.Graph): The RDF graph.

    Returns:
        list: A tuple containing list of dimension resources and a list of theirs attributes.
    """
    year = NS.year
    collector.add((year, RDF.type, RDFS.Property))
    collector.add((year, RDF.type, QB.DimensionProperty))
    collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
    collector.add((year, RDFS.label, Literal("Year", lang="en")))
    collector.add((year, RDFS.range, XSD.gYear))

    waste_category = NS.waste_category
    collector.add((waste_category, RDF.type, RDFS.Property))
    collector.add((waste_category, RDF.type, QB.DimensionProperty))
    collector.add((waste_category, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
    collector.add((waste_category, RDFS.label, Literal("Waste Category", lang="en")))

    sta_pro = NS.stapro
    collector.add((sta_pro, RDF.type, RDFS.Property))
    collector.add((sta_pro, RDFS.domain, waste_category))
    collector.add((sta_pro, RDFS.range, XSD.string))
    collector.add((sta_pro, RDFS.label, Literal("Stapro", lang="cs")))
    collector.add((sta_pro, RDFS.label, Literal("Stapro", lang="en")))

    cznace = NS.cznace
    collector.add((cznace, RDF.type, RDFS.Property))
    collector.add((cznace, RDFS.domain, waste_category))
    collector.add((cznace, RDFS.range, XSD.string))
    collector.add((cznace, RDFS.label, Literal("Cznace", lang="cs")))
    collector.add((cznace, RDFS.label, Literal("Cznace", lang="en")))

    region = NS.region
    collector.add((region, RDF.type, RDFS.Property))
    collector.add((region, RDF.type, QB.DimensionProperty))
    collector.add((region, RDFS.label, Literal("Kraj", lang="cs")))
    collector.add((region, RDFS.label, Literal("Region", lang="en")))
    
    region_name = NS.region_name
    collector.add((region_name, RDF.type, RDFS.Property))
    collector.add((region_name, RDFS.domain, region))
    collector.add((region_name, RDFS.range, XSD.string))
    collector.add((region_name, RDFS.label, Literal("Název kraje", lang="cs")))
    collector.add((region_name, RDFS.label, Literal("Region name", lang="en")))

    region_area = NS.region_area
    collector.add((region_area, RDF.type, RDFS.Property))
    collector.add((region_area, RDFS.domain, region))
    collector.add((region_area, RDFS.range, XSD.string))
    collector.add((region_area, RDFS.label, Literal("Rozloha kraje", lang="cs")))
    collector.add((region_area, RDFS.label, Literal("Region area", lang="en")))

    return ([year, waste_category, region], [[], [sta_pro, cznace], [region_name, region_area]])

def create_measures(collector: Graph) -> list:
    """
    Creates measures in the RDF graph.

    Args:
        collector (rdflib.Graph): The RDF graph.

    Returns:
        list: List of measure nodes.
    """
    population = NS.population
    collector.add((population, RDF.type, QB.MeasureProperty))
    collector.add((population, RDFS.label, Literal("Počet obyvatel", lang="cs")))
    collector.add((population, RDFS.label, Literal("Population", lang="en")))
    collector.add((population, RDFS.range, XSD.int))

    waste_amount = NS.waste_amount
    collector.add((waste_amount, RDF.type, QB.MeasureProperty))
    collector.add((waste_amount, RDFS.label, Literal("Množství odpadu", lang="cs")))
    collector.add((waste_amount, RDFS.label, Literal("Waste Amount", lang="en")))
    collector.add((waste_amount, RDFS.range, XSD.float))

    waste_per_capita = NS.waste_per_capita
    collector.add((waste_per_capita, RDF.type, QB.MeasureProperty))
    collector.add((waste_per_capita, RDFS.label, Literal("Odpad na obyvatele", lang="cs")))
    collector.add((waste_per_capita, RDFS.label, Literal("Waste Per Capita", lang="en")))
    collector.add((waste_per_capita, RDFS.range, XSD.float))

    return [population, waste_amount, waste_per_capita]

def create_structure(collector: Graph, dimensions: list, dimension_attributes: list, measures: list) -> BNode:
    """
    Creates the structure of the RDF Data Cube.

    Args:
        collector (rdflib.Graph): The RDF graph.
        dimensions (list): List of dimension nodes.
        measures (list): List of measure nodes.

    Returns:
        rdflib.BNode: The structure of the RDF Data Cube.
    """
    structure = NS.structure
    collector.add((structure, RDF.type, QB.DataStructureDefinition))

    for index, dimension in enumerate(dimensions):
        component = BNode()
        collector.add((structure, QB.component, component))
        collector.add((component, QB.dimension, dimension))
        collector.add((component, QB.order, Literal(index + 1)))
        attributes = dimension_attributes[index]
        for attribute in attributes:
            att_component = BNode()
            collector.add((component, QB.component, att_component))
            collector.add((att_component, QB.attribute, attribute))

    for measure in measures:
        component = BNode()
        collector.add((structure, QB.component, component))
        collector.add((component, QB.measure, measure))

    return structure

def create_dataset(collector: Graph, structure: BNode) -> BNode:
    """
    Creates the dataset for the RDF Data Cube.

    Args:
        collector (rdflib.Graph): The RDF graph.
        structure (rdflib.BNode): The structure of the RDF Data Cube.

    Returns:
        rdflib.BNode: The dataset for the RDF Data Cube.
    """
    dataset = NSR.dataCubeInstance
    collector.add((dataset, RDF.type, QB.DataSet))
    collector.add((dataset, RDFS.label, Literal("Waste Data Cube", lang="en")))
    collector.add((dataset, QB.structure, structure))

    return dataset

def create_observations(collector: Graph, dataset: BNode, data: pd.DataFrame) -> None:
    """
    Creates observations for the RDF Data Cube.

    Args:
        collector (rdflib.Graph): The RDF graph.
        dataset (rdflib.BNode): The dataset for the RDF Data Cube.
        data (pd.DataFrame): The input DataFrame containing the data.
    """
    for index, row in data.iterrows():
        resource = NSR["observation-" + str(index).zfill(3)]

        collector.add((resource, RDF.type, QB.Observation))
        collector.add((resource, QB.dataSet, dataset))
        
        collector.add((resource, NS.year, Literal(row['year'], datatype=XSD.int)))

        # Dimension: Waste Category
        waste_category = BNode()
        collector.add((resource, NS.waste_category, waste_category))
        collector.add((waste_category, NS.stapro, Literal(row['stapro'], datatype=XSD.string)))
        collector.add((waste_category, NS.cznace, Literal(row['cznace'], datatype=XSD.string)))
        
        # Dimension: Region
        region = BNode()
        collector.add((resource, NS.region, region))
        collector.add((region, NS.region_name, Literal(row['region_name'], datatype=XSD.string)))
        collector.add((region, NS.region_area, Literal(row['region_area'], datatype=XSD.string)))
        
        # Measures
        collector.add((resource, NS.population, Literal(row['population'], datatype=XSD.int)))
        collector.add((resource, NS.waste_amount, Literal(row['waste_amount'], datatype=XSD.float)))
        collector.add((resource, NS.waste_per_capita, Literal(row['waste_per_capita'], datatype=XSD.float)))

def main(input_file_path: str, output_file_path: str) -> None:
    """
    Main function to execute the program.
    """
    data = load_csv_file_as_object(input_file_path)
    data_cube = as_data_cube(data)
    data_cube.serialize(format="turtle", destination=output_file_path)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <input_file_path> <output_file_path>")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])
