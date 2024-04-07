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
from rdflib import Graph, BNode, Literal, Namespace
from rdflib.namespace import RDF, QB, XSD, SKOS, DCTERMS, OWL
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s") 

NS = Namespace("https://ndbi046.pavel.koupil/ontology#")
NSR = Namespace("https://ndbi046.pavel.koupil/resources/")
RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#")

def load_csv_file_as_dataframe(file_path: str) -> pd.DataFrame:
    """
    Load a CSV file as a Pandas DataFrame.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: The loaded DataFrame.
    """
    try:
        result = pd.read_csv(file_path, low_memory=False)
        return result
    except Exception as e:
        logging.error(f"Error loading CSV file: {e}")
        return pd.DataFrame()

def as_data_cube(data: pd.DataFrame) -> Graph:
    """
    Convert data into a Data Cube represented by an RDFLib Graph.

    Args:
        data (pd.DataFrame): The DataFrame containing the data.

    Returns:
        Graph: The Data Cube graph.
    """
    try:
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

        return result
    except Exception as e:
        logging.error(f"Error creating Data Cube: {e}")
        return Graph()

def create_dimensions(collector: Graph) -> tuple:
    """
    Create dimensions for the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add dimensions to.

    Returns:
        list: A tuple containing list of dimension resources and a list of theirs attributes.
    """
    try:
        year = NS.year
        collector.add((year, RDF.type, RDFS.Property))
        collector.add((year, RDF.type, QB.DimensionProperty))
        collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
        collector.add((year, RDFS.label, Literal("Year", lang="en")))
        collector.add((year, RDFS.range, XSD.int))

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
    except Exception as e:
        logging.error(f"Error creating dimensions: {e}")
        return []

def create_measures(collector: Graph) -> list:
    """
    Create measures for the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add measures to.

    Returns:
        list: A list of measure resources.
    """
    try:
        waste_per_capita = NS.waste_per_capita
        collector.add((waste_per_capita, RDF.type, QB.MeasureProperty))
        collector.add((waste_per_capita, RDFS.label, Literal("Odpad na obyvatele", lang="cs")))
        collector.add((waste_per_capita, RDFS.label, Literal("Waste Per Capita", lang="en")))
        collector.add((waste_per_capita, RDFS.range, XSD.float))

        return [waste_per_capita]
    except Exception as e:
        logging.error(f"Error creating measures: {e}")
        return []

def create_structure(collector: Graph, dimensions: list, dimension_attributes: list, measures: list) -> BNode:
    """
    Create the structure of the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add structure to.
        dimensions (list): A list of dimension resources.
        measures (list): A list of measure resources.

    Returns:
        BNode: The structure resource.
    """
    try:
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
    except Exception as e:
        logging.error(f"Error creating structure: {e}")
        return BNode()

def main(input_file_path: str, output_file_path: str):
    try:
        data = load_csv_file_as_dataframe(input_file_path)
        if data is not None:
            data_cube = as_data_cube(data)
            if data_cube is not None:
                data_cube.serialize(format="turtle", destination=output_file_path)
                logging.info("Data Cube serialization successful.")
    except Exception as e:
        logging.error(f"An error occurred: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        logging.error("Usage: python script.py <input_file_path> <output_file_path>")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])