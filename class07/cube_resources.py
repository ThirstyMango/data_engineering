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

NS = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046/ontology#")
NSR = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046/resources/")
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
        create_concept_classes(result)
        create_concepts(result, data)
        dimensions = create_dimensions(result)
        measures = create_measures(result)
        structure = create_structure(result, dimensions, measures)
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
        region = SDMX_CODE.region
        collector.add((region, RDF.type, SKOS.ConceptScheme))        
        collector.add((region, SKOS.prefLabel, Literal("Kraj", lang="cs")))
        collector.add((region, SKOS.prefLabel, Literal("Region", lang="en")))
        collector.add((region, RDFS.label, Literal("Kraj", lang="cs")))
        collector.add((region, RDFS.label, Literal("Region", lang="en")))
        collector.add((region, SKOS.note, Literal("This code list provides a list of regions in Czechia.", lang="en")))
        collector.add((region, RDFS.seeAlso, NSR.Region))

        waste_category = SDMX_CODE.wasteCategory
        collector.add((waste_category, RDF.type, SKOS.ConceptScheme))
        collector.add((waste_category, SKOS.prefLabel, Literal("Kategorie odpadu", lang="cs")))
        collector.add((waste_category, SKOS.prefLabel, Literal("Waste category", lang="en")))
        collector.add((waste_category, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
        collector.add((waste_category, RDFS.label, Literal("Waste category", lang="en")))
        collector.add((waste_category, SKOS.note, Literal("This code list provides a list of waste categories.", lang="en")))
        collector.add((waste_category, RDFS.seeAlso, NSR.WasteCategory))
    except Exception as e:
        logging.error(f"Error creating concept schemes: {e}")

def create_concept_classes(collector: Graph) -> None:
    """
    Create concept classes in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add resource classes to.
    """
    try:
        region = SDMX_CODE.Region
        collector.add((region, RDF.type, RDFS.Class))
        collector.add((region, RDF.type, OWL.Class))
        collector.add((region, RDFS.subClassOf, SKOS.Concept))
        collector.add((region, RDFS.label, Literal("Kraj", lang="cs")))
        collector.add((region, RDFS.label, Literal("Region", lang="en")))
        collector.add((region, SKOS.prefLabel, Literal("Kraj", lang="cs")))
        collector.add((region, SKOS.prefLabel, Literal("Region", lang="en")))
        collector.add((region, RDFS.seeAlso, NSR.region))

        waste_category = SDMX_CODE.WasteCategory
        collector.add((waste_category, RDF.type, RDFS.Class))
        collector.add((waste_category, RDF.type, OWL.Class))
        collector.add((waste_category, RDFS.subClassOf, SKOS.Concept))
        collector.add((waste_category, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
        collector.add((waste_category, RDFS.label, Literal("Waste category", lang="en")))
        collector.add((waste_category, SKOS.prefLabel, Literal("Kategorie odpadu", lang="cs")))
        collector.add((waste_category, SKOS.prefLabel, Literal("Waste category", lang="en")))
        collector.add((waste_category, RDFS.seeAlso, NSR.wasteCategory))
    except Exception as e:
        logging.error(f"Error creating resource classes: {e}")

def create_concepts(collector: Graph, data: pd.DataFrame) -> None:
    """
    Create concepts in the Data Cube based on input DataFrame.

    Args:
        collector (Graph): The Data Cube graph to add resources to.
        data (pd.DataFrame): The DataFrame containing the data.

    Returns:
        None.
    """
    try:
        # Create resources for regions
        regions = data.drop_duplicates(subset=["region_name"])[["region_name", "region_id"]]
        for _, region_row in regions.iterrows():
            region_resource = NSR[f"region/{region_row['region_id']}"]
            collector.add((region_resource, RDF.type, SKOS.Concept))
            collector.add((region_resource, RDF.type, SDMX_CODE.Region))
            collector.add((region_resource, SKOS.topConceptOf, SDMX_CODE.region))
            collector.add((region_resource, SKOS.prefLabel, Literal(region_row["region_name"], lang="cs")))
            collector.add((region_resource, SKOS.inScheme, SDMX_CODE.region))

        # Create resources for waste categories
        waste_categories = data.drop_duplicates(subset=["stapro", "cznace"])[["stapro", "cznace", "cate_id"]]
        for _, waste_row in waste_categories.iterrows():
            waste_category_resource = NSR[f"wasteCategory/{waste_row['cate_id']}"]
            collector.add((waste_category_resource, RDF.type, SKOS.Concept))
            collector.add((waste_category_resource, RDF.type, SDMX_CODE.WasteCategory))
            collector.add((waste_category_resource, SKOS.topConceptOf, SDMX_CODE.wasteCategory))
            if pd.isna(waste_row['cznace']) or waste_row['cznace'] == "":
                collector.add((waste_category_resource, SKOS.prefLabel, Literal(waste_row["stapro"], lang="cs")))
            else:
                collector.add((waste_category_resource, SKOS.prefLabel, Literal(waste_row["cznace"], lang="cs")))
            collector.add((waste_category_resource, SKOS.inScheme, SDMX_CODE.wasteCategory))
    except Exception as e:
        logging.error(f"Error creating resources: {e}")
        return {}


def create_dimensions(collector: Graph) -> list:
    """
    Create dimensions in the Data Cube.

    Args:
        collector (Graph): The Data Cube graph to add dimensions to.

    Returns:
        list: A list containing dimension resources.
    """
    try:
        year = NS.year
        collector.add((year, RDF.type, RDFS.Property))
        collector.add((year, RDF.type, QB.DimensionProperty))
        collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
        collector.add((year, RDFS.label, Literal("Year", lang="en")))
        collector.add((year, RDFS.subPropertyOf, SDMX_CONCEPT.Freq))
        collector.add((year, RDFS.range, XSD.int))
        collector.add((year, QB.concept, SDMX_CONCEPT.freq))

        waste_category = NS.waste_category
        collector.add((waste_category, RDF.type, RDFS.Property))
        collector.add((waste_category, RDF.type, QB.DimensionProperty))
        collector.add((waste_category, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
        collector.add((waste_category, RDFS.label, Literal("Waste Category", lang="en")))
        collector.add((waste_category, RDFS.subPropertyOf, SDMX_CODE.WasteCategory))
        collector.add((waste_category, RDFS.range, SDMX_CODE.WasteCategory))
        collector.add((waste_category, QB.codeList, SDMX_CODE.wasteCategory))

        region = NS.region
        collector.add((region, RDF.type, RDFS.Property))
        collector.add((region, RDF.type, QB.DimensionProperty))
        collector.add((region, RDFS.label, Literal("Kraj", lang="cs")))
        collector.add((region, RDFS.label, Literal("Region", lang="en")))
        collector.add((region, RDFS.subPropertyOf, SDMX_CODE.Region))
        collector.add((region, RDFS.range, SDMX_CODE.Region))
        collector.add((region, QB.codeList, SDMX_CODE.region))

        return [year, waste_category, region]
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

def create_structure(collector: Graph, dimensions: list, measures: list) -> BNode:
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
            collector.add((resource, NS.waste_category, NSR[f"wasteCategory/{row['cate_id']}"]))
            
            # Dimension: Region
            collector.add((resource, NS.region, NSR[f"region/{row['region_id']}"]))
            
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
