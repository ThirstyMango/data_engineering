#!/usr/bin/env python3
import pandas as pd
from rdflib import Graph, BNode, Literal, Namespace
from rdflib.namespace import RDF, QB, XSD, SKOS, DCTERMS, OWL

NS = Namespace("https://ndbi046.pavel.koupil/ontology#")
NSR = Namespace("https://ndbi046.pavel.koupil/resources/")
RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#")

def load_csv_file_as_object(file_path: str):
    result = pd.read_csv(file_path, low_memory=False)
    return result

def as_data_cube(data):
    result = Graph()

    # Bind namespaces to prefixes
    result.bind("ndbi", NS)
    result.bind("ndbi-r", NSR)
    result.bind("rdfs", RDFS)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)
    result.bind("owl", OWL)

    dimensions = create_dimensions(result)
    measures = create_measures(result)
    structure = create_structure(result, dimensions, measures)
    dataset = create_dataset(result, structure)
    create_observations(result, dataset, data)

    return result

def create_dimensions(collector: Graph):
    year = NS.year
    collector.add((year, RDF.type, RDFS.Property))
    collector.add((year, RDF.type, QB.DimensionProperty))
    collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
    collector.add((year, RDFS.label, Literal("Year", lang="en")))
    collector.add((year, RDFS.range, XSD.gYear))

    waste_category = NS.waste_category
    collector.add((waste_category, RDF.type, RDFS.Property))
    collector.add((waste_category, RDF.type, OWL.Class))
    collector.add((waste_category, RDFS.label, Literal("Waste Category", lang="en")))

    sta_pro = NS.stapro
    collector.add((sta_pro, RDF.type, RDFS.Property))
    collector.add((sta_pro, RDFS.domain, waste_category))
    collector.add((sta_pro, RDFS.range, XSD.string))

    cznace = NS.cznace
    collector.add((cznace, RDF.type, RDFS.Property))
    collector.add((cznace, RDFS.domain, waste_category))
    collector.add((cznace, RDFS.range, XSD.string))

    region = NS.region
    collector.add((region, RDF.type, RDFS.Property))
    collector.add((region, RDF.type, OWL.Class))
    collector.add((region, RDFS.label, Literal("Region", lang="en")))
    
    region_name = NS.region_name
    collector.add((region_name, RDF.type, RDFS.Property))
    collector.add((region_name, RDFS.domain, region))
    collector.add((region_name, RDFS.range, XSD.string))

    region_area = NS.region_area
    collector.add((region_area, RDF.type, RDFS.Property))
    collector.add((region_area, RDFS.domain, region))
    collector.add((region_area, RDFS.range, XSD.string))

    return [year, waste_category, region]

def create_measures(collector: Graph):
    population = NS.population
    collector.add((population, RDF.type, QB.MeasureProperty))
    collector.add((population, RDFS.label, Literal("Population", lang="en")))
    collector.add((population, RDFS.range, XSD.integer))

    waste_amount = NS.waste_amount
    collector.add((waste_amount, RDF.type, QB.MeasureProperty))
    collector.add((waste_amount, RDFS.label, Literal("Waste Amount", lang="en")))
    collector.add((waste_amount, RDFS.range, XSD.float))

    waste_per_capita = NS.waste_per_capita
    collector.add((waste_per_capita, RDF.type, QB.MeasureProperty))
    collector.add((waste_per_capita, RDFS.label, Literal("Waste Per Capita", lang="en")))
    collector.add((waste_per_capita, RDFS.range, XSD.float))

    return [population, waste_amount, waste_per_capita]

def create_structure(collector: Graph, dimensions, measures):
    structure = NS.structure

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

def create_dataset(collector: Graph, structure):
    dataset = NSR.dataCubeInstance
    collector.add((dataset, RDF.type, QB.DataSet))
    collector.add((dataset, RDFS.label, Literal("Produkce odpadů v krajích České republiky", lang="en")))
    collector.add((dataset, RDFS.label, Literal("Waste Data Cube", lang="en")))
    collector.add((dataset, QB.structure, structure))
    collector.add((dataset, DCTERMS.publisher, Literal("Publisher Name", lang="en")))
    collector.add((dataset, DCTERMS.issued, Literal("2024-04-04", datatype=XSD.date)))
    collector.add((dataset, DCTERMS.modified, Literal("2024-04-04", datatype=XSD.date)))
    collector.add((dataset, DCTERMS.title, Literal("Produkce odpadů v krajích České republiky", lang="en")))
    collector.add((dataset, DCTERMS.title, Literal("Waste Data Cube", lang="en")))
    collector.add((dataset, DCTERMS.license, Literal("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/LICENSE", datatype=XSD.anyURI)))

    return dataset

def create_observations(collector: Graph, dataset, data: pd.DataFrame):
    for index, row in data.iterrows():
        resource = NSR["observation-" + str(index).zfill(3)]

        #observation = BNode()
        collector.add((resource, RDF.type, QB.Observation))
        collector.add((resource, QB.dataSet, dataset))
        
        collector.add((resource, NS.year, Literal(row['year'], datatype=XSD.integer)))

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
        collector.add((resource, NS.population, Literal(row['population'], datatype=XSD.integer)))
        collector.add((resource, NS.waste_amount, Literal(row['waste_amount'], datatype=XSD.float)))
        collector.add((resource, NS.waste_per_capita, Literal(row['waste_per_capita'], datatype=XSD.float)))

def main():
    file_path = "dataset.csv"
    data = load_csv_file_as_object(file_path)
    data_cube = as_data_cube(data)
    data_cube.serialize(format="turtle", destination="data_cube.ttl")

if __name__ == "__main__":
    main()
