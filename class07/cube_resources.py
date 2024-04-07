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
SDMX_DIMENSION = Namespace("http://purl.org/linked-data/sdmx/2009/dimension#")
SDMX_CONCEPT = Namespace("http://purl.org/linked-data/sdmx/2009/concept#")
SDMX_MEASURE = Namespace("http://purl.org/linked-data/sdmx/2009/measure#")
SDMX_CODE = Namespace("http://purl.org/linked-data/sdmx/2009/code#")

def load_csv_file_as_dataframe(file_path: str) -> pd.DataFrame:
    """
    Load a CSV file as a pandas DataFrame.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: The loaded DataFrame.
    """
    try:
        result = pd.read_csv(file_path, low_memory=False)
        logging.info("CSV file loaded successfully.")
        return result
    except Exception as e:
        logging.error(f"Error loading CSV file: {e}")
        return None

def as_data_cube(data: pd.DataFrame) -> Graph:
    """
    Convert a pandas DataFrame to a Data Cube graph.

    Args:
        data (pd.DataFrame): The input DataFrame.

    Returns:
        Graph: The resulting Data Cube graph.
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
        result.bind("sdmx-code", SDMX_CODE)
        result.bind("sdmx-measure", SDMX_MEASURE)
        result.bind("sdmx-concept", SDMX_CONCEPT)
        result.bind("sdmx-dimension", SDMX_DIMENSION)

        create_concept_schemes(result)
        create_resource_classes(result)
        create_resources(result, data)
        dimensions, dimension_attributes = create_dimensions(result)
        measures = create_measures(result)
        structure = create_structure(result, dimensions, dimension_attributes, measures)
        dataset = create_dataset(result, structure)
        create_observations(result, dataset, data)

        logging.info("Data Cube creation successful.")
        return result
    except Exception as e:
        logging.error(f"Error creating Data Cube: {e}")
        return None

def create_concept_schemes(collector: Graph) -> None:
    """
    Create concept schemes in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add concept schemes to.
    """
    try:
        year_scheme = NSR.year
        collector.add((year_scheme, RDF.type, SKOS.ConceptScheme))
        collector.add((year_scheme, RDFS.label, Literal("Rok", lang="cs")))
        collector.add((year_scheme, RDFS.label, Literal("Year", lang="en")))
        collector.add((year_scheme, SKOS.prefLabel, Literal("Rok", lang="cs")))
        collector.add((year_scheme, SKOS.prefLabel, Literal("Year", lang="en")))
        collector.add((year_scheme, RDFS.seeAlso, NSR.year))

        region_name_scheme = NSR.regionName
        collector.add((region_name_scheme, RDF.type, SKOS.ConceptScheme))
        collector.add((region_name_scheme, RDFS.label, Literal("Název kraje", lang="cs")))
        collector.add((region_name_scheme, RDFS.label, Literal("Region name", lang="en")))
        collector.add((region_name_scheme, SKOS.prefLabel, Literal("Název kraje", lang="cs")))
        collector.add((region_name_scheme, SKOS.prefLabel, Literal("Region name", lang="en")))
        collector.add((region_name_scheme, RDFS.seeAlso, NSR.regionName))

        stapro_scheme = NSR.stapro
        collector.add((stapro_scheme, RDF.type, SKOS.ConceptScheme))
        collector.add((stapro_scheme, RDFS.label, Literal("Stapro", lang="cs")))
        collector.add((stapro_scheme, RDFS.label, Literal("Stapro", lang="en")))
        collector.add((stapro_scheme, SKOS.prefLabel, Literal("Stapro", lang="cs")))
        collector.add((stapro_scheme, SKOS.prefLabel, Literal("Stapro", lang="en")))
        collector.add((stapro_scheme, RDFS.seeAlso, NSR.stapro))

        cznace_scheme = NSR.cznace
        collector.add((cznace_scheme, RDF.type, SKOS.ConceptScheme))
        collector.add((cznace_scheme, RDFS.label, Literal("Cznace", lang="cs")))
        collector.add((cznace_scheme, RDFS.label, Literal("Cznace", lang="en")))
        collector.add((cznace_scheme, SKOS.prefLabel, Literal("Cznace", lang="cs")))
        collector.add((cznace_scheme, SKOS.prefLabel, Literal("Cznace", lang="en")))
        collector.add((cznace_scheme, RDFS.seeAlso, NSR.cznace))
    except Exception as e:
        logging.error(f"Error creating concept schemes: {e}")

def create_resource_classes(collector: Graph) -> None:
    """
    Create resource classes in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add resource classes to.
    """
    try:
        year = NSR.Year
        collector.add((year, RDF.type, RDFS.Class))
        collector.add((year, RDF.type, OWL.Class))
        collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
        collector.add((year, RDFS.label, Literal("Year", lang="en")))
        collector.add((year, SKOS.prefLabel, Literal("Rok", lang="cs")))
        collector.add((year, SKOS.prefLabel, Literal("Year", lang="en")))
        collector.add((year, RDFS.seeAlso, NSR.Year))

        region_name = NSR.RegionName
        collector.add((region_name, RDF.type, RDFS.Class))
        collector.add((region_name, RDF.type, OWL.Class))
        collector.add((region_name, RDFS.label, Literal("Název kraje", lang="cs")))
        collector.add((region_name, RDFS.label, Literal("Region name", lang="en")))
        collector.add((region_name, SKOS.prefLabel, Literal("Název kraje", lang="cs")))
        collector.add((region_name, SKOS.prefLabel, Literal("Region name", lang="en")))
        collector.add((region_name, RDFS.seeAlso, NSR.RegionName))

        stapro = NSR.Stapro
        collector.add((stapro, RDF.type, RDFS.Class))
        collector.add((stapro, RDF.type, OWL.Class))
        collector.add((stapro, RDFS.label, Literal("Stapro", lang="cs")))
        collector.add((stapro, RDFS.label, Literal("Stapro", lang="en")))
        collector.add((stapro, SKOS.prefLabel, Literal("Stapro", lang="cs")))
        collector.add((stapro, SKOS.prefLabel, Literal("Stapro", lang="en")))
        collector.add((stapro, RDFS.seeAlso, NSR.Stapro))

        cznace = NSR.Cznace
        collector.add((cznace, RDF.type, RDFS.Class))
        collector.add((cznace, RDF.type, OWL.Class))
        collector.add((cznace, RDFS.label, Literal("Cznace", lang="cs")))
        collector.add((cznace, RDFS.label, Literal("Cznace", lang="en")))
        collector.add((cznace, SKOS.prefLabel, Literal("Cznace", lang="cs")))
        collector.add((cznace, SKOS.prefLabel, Literal("Cznace", lang="en")))
        collector.add((cznace, RDFS.seeAlso, NSR.Cznace))
    except Exception as e:
        logging.error(f"Error creating resource classes: {e}")

def create_resources(collector: Graph, data: pd.DataFrame) -> None:
    """
    Create resources in the Data Cube based on input DataFrame.

    Args:
        collector (Graph): The Data Cube graph to add resources to.
        data (pd.DataFrame): The DataFrame containing the data.

    Returns:
        dict: A mapping object.
    """
    try:
        # Create resources for years
        years = data["year"].unique()
        for year in years:
            year_resource = NSR[f"year/{year}"]
            collector.add((year_resource, RDF.type, SKOS.Concept))
            collector.add((year_resource, RDF.type, SDMX_CODE.Area))
            collector.add((year_resource, RDF.type, NSR.Year))
            collector.add((year_resource, RDFS.label, Literal(year, lang="cs")))
            collector.add((year_resource, SKOS.prefLabel, Literal(year, lang="cs")))
            collector.add((year_resource, SKOS.inScheme, NSR.year))
            collector.add((year_resource, SKOS.inScheme, SDMX_CODE.timePeriod))
        
        # Create resources for region names
        region_names = data["region_name"].unique()
        region_names_index = pd.Index(region_names)
        data["region_name_index"] = data["region_name"].apply(lambda x: region_names_index.get_loc(x))
        for index,region_name in enumerate(region_names):
            region_name_resource = NSR[f"region_name/{index}"]
            collector.add((region_name_resource, RDF.type, SKOS.Concept))
            collector.add((region_name_resource, RDF.type, SDMX_CODE.Region))
            collector.add((region_name_resource, RDF.type, NSR.RegionName))
            collector.add((region_name_resource, RDFS.label, Literal(region_name, lang="cs")))
            collector.add((region_name_resource, SKOS.prefLabel, Literal(region_name, lang="cs")))
            collector.add((region_name_resource, SKOS.inScheme, NSR.regionName))
            collector.add((region_name_resource, SKOS.inScheme, SDMX_CODE.region))

        # Create resources for stapros
        stapros = data["stapro"].unique()
        stapros_index = pd.Index(stapros)
        data["stapro_index"] = data["stapro"].apply(lambda x: stapros_index.get_loc(x))
        for index, stapro in enumerate(stapros):
            stapro_resource = NSR[f"stapro/{index}"]
            collector.add((stapro_resource, RDF.type, SKOS.Concept))
            collector.add((stapro_resource, RDF.type, NSR.Stapro))
            collector.add((stapro_resource, RDFS.label, Literal(stapro, lang="cs")))
            collector.add((stapro_resource, SKOS.prefLabel, Literal(stapro, lang="cs")))
            collector.add((stapro_resource, SKOS.inScheme, NSR.stapro))

        # Create resources for cznaces
        cznaces = data["cznace"].unique()
        cznaces_index = pd.Index(cznaces)
        data["cznace_index"] = data["cznace"].apply(lambda x: cznaces_index.get_loc(x))
        for index, cznace in enumerate(cznaces):
            cznace_resource = NSR[f"cznace/{index}"]
            collector.add((cznace_resource, RDF.type, SKOS.Concept))
            collector.add((cznace_resource, RDF.type, NSR.Cznace))
            collector.add((cznace_resource, RDFS.label, Literal(cznace, lang="cs")))
            collector.add((cznace_resource, SKOS.prefLabel, Literal(cznace, lang="cs")))
            collector.add((cznace_resource, SKOS.inScheme, NSR.cznace))
    except Exception as e:
        logging.error(f"Error creating resources: {e}")
        return {}


def create_dimensions(collector: Graph) -> tuple:
    """
    Create dimensions in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add dimensions to.

    Returns:
        list: A tuple containing list of dimension resources and a list of theirs attributes.
    """
    try:
        year = NS.year
        collector.add((year, RDF.type, RDFS.Property))
        collector.add((year, RDF.type, QB.DimensionProperty))
        collector.add((year, RDF.type, QB.CodedProperty))
        collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
        collector.add((year, RDFS.label, Literal("Year", lang="en")))
        collector.add((year, RDFS.range, XSD.int))
        collector.add((year, QB.codeList, NSR.Year))
        collector.add((year, QB.concept, SDMX_CONCEPT.refPeriod))
        collector.add((year, RDFS.subPropertyOf, SDMX_DIMENSION.refPeriod))

        waste_category = NS.waste_category
        collector.add((waste_category, RDF.type, RDFS.Property))
        collector.add((waste_category, RDF.type, QB.DimensionProperty))
        collector.add((waste_category, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
        collector.add((waste_category, RDFS.label, Literal("Waste Category", lang="en")))

        stapro = NS.stapro
        collector.add((stapro, RDF.type, RDFS.Property))
        collector.add((stapro, RDF.type, QB.CodedProperty))
        collector.add((stapro, RDFS.label, Literal("Stapro", lang="cs")))
        collector.add((stapro, RDFS.label, Literal("Stapro", lang="en")))
        collector.add((stapro, RDFS.domain, waste_category))
        collector.add((stapro, RDFS.range, NSR.Stapro))

        cznace = NS.cznace
        collector.add((cznace, RDF.type, RDFS.Property))
        collector.add((cznace, RDF.type, QB.CodedProperty))
        collector.add((cznace, RDFS.label, Literal("Cznace", lang="cs")))
        collector.add((cznace, RDFS.label, Literal("Cznace", lang="en")))
        collector.add((cznace, RDFS.domain, waste_category))
        collector.add((cznace, RDFS.range, NSR.Cznace))

        region = NS.region
        collector.add((region, RDF.type, RDFS.Property))
        collector.add((region, RDF.type, QB.DimensionProperty))
        collector.add((region, RDFS.label, Literal("Kraj", lang="cs")))
        collector.add((region, RDFS.label, Literal("Region", lang="en")))

        region_name = NS.region_name
        collector.add((region_name, RDF.type, RDFS.Property))
        collector.add((region_name, RDF.type, QB.CodedProperty))
        collector.add((region_name, RDFS.label, Literal("Název kraje", lang="cs")))
        collector.add((region_name, RDFS.label, Literal("Region name", lang="en")))
        collector.add((region_name, RDFS.domain, region))
        collector.add((region_name, RDFS.range, NSR.RegionName))
        collector.add((region_name, QB.concept, SDMX_CONCEPT.refArea))
        collector.add((region_name, RDFS.subPropertyOf, SDMX_DIMENSION.refArea))

        region_area = NS.region_area
        collector.add((region_area, RDF.type, RDFS.Property))
        collector.add((region_area, RDFS.label, Literal("Rozloha kraje", lang="cs")))
        collector.add((region_area, RDFS.label, Literal("Region area", lang="en")))
        collector.add((region_area, RDFS.domain, region))
        collector.add((region_area, RDFS.range, XSD.float))

        return ([year, waste_category, region], [[], [stapro, cznace], [region_name, region_area]])
    except Exception as e:
        logging.error(f"Error creating dimensions: {e}")
        return []

def create_measures(collector: Graph) -> list:
    """
    Create measures in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add measures to.

    Returns:
        list: List of created measure resources.
    """
    try:
        waste_per_capita = NS.waste_per_capita
        collector.add((waste_per_capita, RDF.type, RDFS.Property))
        collector.add((waste_per_capita, RDF.type, QB.MeasureProperty))
        collector.add((waste_per_capita, RDFS.label, Literal("Odpad na obyvatele", lang="cs")))
        collector.add((waste_per_capita, RDFS.label, Literal("Waste Per Capita", lang="en")))
        collector.add((waste_per_capita, RDFS.range, XSD.float))
        collector.add((waste_per_capita, RDFS.subPropertyOf, SDMX_MEASURE.obsValue))

        return [waste_per_capita]
    except Exception as e:
        logging.error(f"Error creating measures: {e}")
        return []

def create_structure(collector: Graph, dimensions: list, dimension_attributes: list, measures: list) -> BNode:
    """
    Create the structure in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add structure to.
        dimensions (list): List of dimension resources.
        measures (list): List of measure resources.

    Returns:
        BNode: The created structure resource.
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
        return None

def create_dataset(collector: Graph, structure: BNode) -> BNode:
    """
    Create the dataset in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add dataset to.
        structure (BNode): The structure resource.

    Returns:
        BNode: The created dataset resource.
    """
    try:
        dataset = NSR.dataCubeInstance
        collector.add((dataset, RDF.type, QB.DataSet))
        collector.add((dataset, RDFS.label, Literal("Produkce odpadů v krajích České republiky", lang="cs")))
        collector.add((dataset, RDFS.label, Literal("Waste Data Cube", lang="en")))
        collector.add((dataset, QB.structure, structure))
        collector.add((dataset, DCTERMS.publisher, Literal("Pavel Koupil", lang="en")))
        collector.add((dataset, DCTERMS.issued, Literal("2024-04-04", datatype=XSD.date)))
        collector.add((dataset, DCTERMS.modified, Literal("2024-04-04", datatype=XSD.date)))
        collector.add((dataset, DCTERMS.title, Literal("Produkce odpadů v krajích České republiky", lang="cs")))
        collector.add((dataset, DCTERMS.title, Literal("Waste Data Cube", lang="en")))
        collector.add((dataset, DCTERMS.license, Literal("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/LICENSE", datatype=XSD.anyURI)))

        return dataset
    except Exception as e:
        logging.error(f"Error creating dataset: {e}")
        return None

def create_observations(collector: Graph, dataset, data: pd.DataFrame):
    """
    Create observations in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add observations to.
        dataset: The dataset resource.
        data (pd.DataFrame): The DataFrame containing observation data.

    Returns:
        None
    """
    try:
        for index, row in data.iterrows():
            resource = NSR["observation-" + str(index).zfill(3)]

            #observation = BNode()
            collector.add((resource, RDF.type, QB.Observation))
            collector.add((resource, QB.dataSet, dataset))
            
            collector.add((resource, NS.year, NSR[f"year/{row['year']}"]))

            # Dimension: Waste Category
            waste_category = BNode()
            collector.add((resource, NS.waste_category, waste_category))
            collector.add((waste_category, NS.stapro, NSR[f"stapro/{row['stapro_index']}"]))
            collector.add((waste_category, NS.cznace, NSR[f"cznace/{row['cznace_index']}"]))
            
            # Dimension: Region
            region = BNode()
            collector.add((resource, NS.region, region))
            collector.add((region, NS.region_name, NSR[f"region_name/{row['region_name_index']}"]))
            collector.add((region, NS.region_area, Literal(row['region_area'], datatype=XSD.string)))
            
            # Measures
            collector.add((resource, NS.waste_per_capita, Literal(row['waste_per_capita'], datatype=XSD.float)))
    except Exception as e:
        logging.error(f"Error creating observations: {e}")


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
