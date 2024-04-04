#!/usr/bin/env python3
import pandas as pd
import urllib.parse
from rdflib import Graph, BNode, Literal, Namespace
from rdflib.namespace import RDF, QB, XSD, SKOS, DCTERMS, OWL

NS = Namespace("https://ndbi046.pavel.koupil/ontology#")
NSR = Namespace("https://ndbi046.pavel.koupil/resources/")
RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#")
SDMX_CONCEPT = Namespace("http://purl.org/linked-data/sdmx/2009/concept#")
SDMX_MEASURE = Namespace("http://purl.org/linked-data/sdmx/2009/measure#")
SDMX_CODE = Namespace("http://purl.org/linked-data/sdmx/2009/code#")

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
    result.bind("sdmx-code", SDMX_CODE)
    result.bind("sdmx-measure", SDMX_MEASURE)
    result.bind("sdmx-concept", SDMX_CONCEPT)

    create_concept_schemes(result)
    create_resource_classes(result)
    map = create_resources(result, data)
    dimensions = create_dimensions(result)
    measures = create_measures(result)
    structure = create_structure(result, dimensions, measures)
    dataset = create_dataset(result, structure)
    create_observations(result, dataset, data, map)

    return result

def create_concept_schemes(collector: Graph):
    year_scheme = NSR.year_scheme
    collector.add((year_scheme, RDF.type, SKOS.ConceptScheme))
    collector.add((year_scheme, RDFS.label, Literal("Rok", lang="cs")))
    collector.add((year_scheme, RDFS.label, Literal("Year", lang="en")))
    collector.add((year_scheme, SKOS.prefLabel, Literal("Rok", lang="cs")))
    collector.add((year_scheme, SKOS.prefLabel, Literal("Year", lang="en")))
    collector.add((year_scheme, RDFS.seeAlso, NSR.year_scheme))
    
    #waste_category_scheme = NS.waste_category_scheme
    #collector.add((waste_category_scheme, RDF.type, SKOS.ConceptScheme))
    #collector.add((waste_category_scheme, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
    #collector.add((waste_category_scheme, RDFS.label, Literal("Waste category", lang="en")))
    #collector.add((waste_category_scheme, SKOS.prefLabel, Literal("Kategorie odpadu", lang="cs")))
    #collector.add((waste_category_scheme, SKOS.prefLabel, Literal("Waste category", lang="en")))
    #collector.add((waste_category_scheme, RDFS.seeAlso, NSR.waste_category_scheme))
    
    #region_scheme = NSR.region_scheme
    #collector.add((region_scheme, RDF.type, SKOS.ConceptScheme))
    #collector.add((region_scheme, RDFS.label, Literal("Kraj", lang="cs")))
    #collector.add((region_scheme, RDFS.label, Literal("Region", lang="en")))
    #collector.add((region_scheme, SKOS.prefLabel, Literal("Kraj", lang="cs")))
    #collector.add((region_scheme, SKOS.prefLabel, Literal("Region", lang="en")))
    #collector.add((region_scheme, RDFS.seeAlso, NSR.region_scheme))

    region_name_scheme = NSR.region_name_scheme
    collector.add((region_name_scheme, RDF.type, SKOS.ConceptScheme))
    collector.add((region_name_scheme, RDFS.label, Literal("Název kraje", lang="cs")))
    collector.add((region_name_scheme, RDFS.label, Literal("Region name", lang="en")))
    collector.add((region_name_scheme, SKOS.prefLabel, Literal("Název kraje", lang="cs")))
    collector.add((region_name_scheme, SKOS.prefLabel, Literal("Region name", lang="en")))
    collector.add((region_name_scheme, RDFS.seeAlso, NSR.region_name_scheme))

    #region_area_scheme = NSR.region_area_scheme
    #collector.add((region_area_scheme, RDF.type, SKOS.ConceptScheme))
    #collector.add((region_area_scheme, RDFS.label, Literal("Rozloha kraje", lang="cs")))
    #collector.add((region_area_scheme, RDFS.label, Literal("Region area", lang="en")))
    #collector.add((region_area_scheme, SKOS.prefLabel, Literal("Rozloha kraje", lang="cs")))
    #collector.add((region_area_scheme, SKOS.prefLabel, Literal("Region area", lang="en")))
    #collector.add((region_area_scheme, RDFS.seeAlso, NSR.region_area_scheme))

    stapro_scheme = NSR.stapro_scheme
    collector.add((stapro_scheme, RDF.type, SKOS.ConceptScheme))
    collector.add((stapro_scheme, RDFS.label, Literal("Stapro", lang="cs")))
    collector.add((stapro_scheme, RDFS.label, Literal("Stapro", lang="en")))
    collector.add((stapro_scheme, SKOS.prefLabel, Literal("Stapro", lang="cs")))
    collector.add((stapro_scheme, SKOS.prefLabel, Literal("Stapro", lang="en")))
    collector.add((stapro_scheme, RDFS.seeAlso, NSR.stapro_scheme))

    cznace_scheme = NSR.cznace_scheme
    collector.add((cznace_scheme, RDF.type, SKOS.ConceptScheme))
    collector.add((cznace_scheme, RDFS.label, Literal("Cznace", lang="cs")))
    collector.add((cznace_scheme, RDFS.label, Literal("Cznace", lang="en")))
    collector.add((cznace_scheme, SKOS.prefLabel, Literal("Cznace", lang="cs")))
    collector.add((cznace_scheme, SKOS.prefLabel, Literal("Cznace", lang="en")))
    collector.add((cznace_scheme, RDFS.seeAlso, NSR.cznace_scheme))


def create_resource_classes(collector: Graph):
    year = NSR.year
    collector.add((year, RDF.type, RDFS.Class))
    collector.add((year, RDF.type, OWL.Class))
    collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
    collector.add((year, RDFS.label, Literal("Year", lang="en")))
    collector.add((year, SKOS.prefLabel, Literal("Rok", lang="cs")))
    collector.add((year, SKOS.prefLabel, Literal("Year", lang="en")))
    collector.add((year, RDFS.seeAlso, NSR.year))
    
    #waste_category = NSR.waste_category
    #collector.add((waste_category, RDF.type, RDFS.Class))
    #collector.add((waste_category, RDF.type, OWL.Class))
    #collector.add((waste_category, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
    #collector.add((waste_category, RDFS.label, Literal("Waste category", lang="en")))
    #collector.add((waste_category, SKOS.prefLabel, Literal("Kategorie odpadu", lang="cs")))
    #collector.add((waste_category, SKOS.prefLabel, Literal("Waste category", lang="en")))
    #collector.add((waste_category, RDFS.seeAlso, NSR.waste_category))
    
    #region = NSR.region
    #collector.add((region, RDF.type, RDFS.Class))
    #collector.add((region, RDF.type, OWL.Class))
    #collector.add((region, RDFS.label, Literal("Kraj", lang="cs")))
    #collector.add((region, RDFS.label, Literal("Region", lang="en")))
    #collector.add((region, SKOS.prefLabel, Literal("Kraj", lang="cs")))
    #collector.add((region, SKOS.prefLabel, Literal("Region", lang="en")))
    #collector.add((region, RDFS.seeAlso, NSR.region))

    region_name = NSR.region_name
    collector.add((region_name, RDF.type, RDFS.Class))
    collector.add((region_name, RDF.type, OWL.Class))
    collector.add((region_name, RDFS.label, Literal("Název kraje", lang="cs")))
    collector.add((region_name, RDFS.label, Literal("Region name", lang="en")))
    collector.add((region_name, SKOS.prefLabel, Literal("Název kraje", lang="cs")))
    collector.add((region_name, SKOS.prefLabel, Literal("Region name", lang="en")))
    collector.add((region_name, RDFS.seeAlso, NSR.region_name))

    #region_area = NSR.region_area
    #collector.add((region_area, RDF.type, RDFS.Class))
    #collector.add((region_area, RDF.type, OWL.Class))
    #collector.add((region_area, RDFS.label, Literal("Rozloha kraje", lang="cs")))
    #collector.add((region_area, RDFS.label, Literal("Region area", lang="en")))
    #collector.add((region_area, SKOS.prefLabel, Literal("Rozloha kraje", lang="cs")))
    #collector.add((region_area, SKOS.prefLabel, Literal("Region area", lang="en")))
    #collector.add((region_area, RDFS.seeAlso, NSR.region_area))

    stapro = NSR.stapro
    collector.add((stapro, RDF.type, RDFS.Class))
    collector.add((stapro, RDF.type, OWL.Class))
    collector.add((stapro, RDFS.label, Literal("Stapro", lang="cs")))
    collector.add((stapro, RDFS.label, Literal("Stapro", lang="en")))
    collector.add((stapro, SKOS.prefLabel, Literal("Stapro", lang="cs")))
    collector.add((stapro, SKOS.prefLabel, Literal("Stapro", lang="en")))
    collector.add((stapro, RDFS.seeAlso, NSR.stapro))

    cznace = NSR.cznace
    collector.add((cznace, RDF.type, RDFS.Class))
    collector.add((cznace, RDF.type, OWL.Class))
    collector.add((cznace, RDFS.label, Literal("Cznace", lang="cs")))
    collector.add((cznace, RDFS.label, Literal("Cznace", lang="en")))
    collector.add((cznace, SKOS.prefLabel, Literal("Cznace", lang="cs")))
    collector.add((cznace, SKOS.prefLabel, Literal("Cznace", lang="en")))
    collector.add((cznace, RDFS.seeAlso, NSR.cznace))

def create_resources(collector: Graph, data: pd.DataFrame):
    years = data["year"].unique()
    for year in years:
        year_resource = NSR[f"year/{year}"]
        collector.add((year_resource, RDF.type, SKOS.Concept))
        collector.add((year_resource, RDF.type, SDMX_CODE.Area))
        collector.add((year_resource, RDF.type, NSR.year))
        collector.add((year_resource, RDFS.label, Literal(year, lang="cs")))
        collector.add((year_resource, SKOS.prefLabel, Literal(year, lang="cs")))
        collector.add((year_resource, SKOS.inScheme, NSR.year))
        collector.add((year_resource, SKOS.inScheme, SDMX_CODE.timePeriod))
    

    map = {}
    
    region_names = data["region_name"].unique()
    for index,region_name in enumerate(region_names):
        #encoded_region_name = urllib.parse.quote(region_name.encode(), safe='')
        map['REG::' + str(region_name)] = index
        region_name_resource = NSR[f"region_name/{index}"]
        collector.add((region_name_resource, RDF.type, SKOS.Concept))
        collector.add((region_name_resource, RDF.type, SDMX_CODE.Region))
        collector.add((region_name_resource, RDF.type, NSR.region_name))
        collector.add((region_name_resource, RDFS.label, Literal(region_name, lang="cs")))
        collector.add((region_name_resource, SKOS.prefLabel, Literal(region_name, lang="cs")))
        collector.add((region_name_resource, SKOS.inScheme, NSR.region_name))
        collector.add((region_name_resource, SKOS.inScheme, SDMX_CODE.region))

    stapros = data["stapro"].unique()
    for index, stapro in enumerate(stapros):
        #encoded_stapro = urllib.parse.quote(stapro.encode(), safe='')
        map['STA::' + str(stapro)] = index
        stapro_resource = NSR[f"stapro/{index}"]
        collector.add((stapro_resource, RDF.type, SKOS.Concept))
        #collector.add((stapro_resource, RDF.type, SDMX_CODE.Category))
        collector.add((stapro_resource, RDF.type, NSR.stapro))
        collector.add((stapro_resource, RDFS.label, Literal(stapro, lang="cs")))
        collector.add((stapro_resource, SKOS.prefLabel, Literal(stapro, lang="cs")))
        collector.add((stapro_resource, SKOS.inScheme, NSR.stapro))
        #collector.add((stapro_resource, SKOS.inScheme, SDMX_CODE.category))


    #cznaces = data.dropna(subset="cznace")["cznace"].unique()
    cznaces = data["cznace"].unique()
    for index, cznace in enumerate(cznaces):
        #encoded_cznace = urllib.parse.quote(cznace, safe='')
        map['CZN::' + str(cznace)] = index
        cznace_resource = NSR[f"cznace/{index}"]
        collector.add((cznace_resource, RDF.type, SKOS.Concept))
        #collector.add((cznace_resource, RDF.type, SDMX_CODE.Category))
        collector.add((cznace_resource, RDF.type, NSR.cznace))
        collector.add((cznace_resource, RDFS.label, Literal(cznace, lang="cs")))
        collector.add((cznace_resource, SKOS.prefLabel, Literal(cznace, lang="cs")))
        collector.add((cznace_resource, SKOS.inScheme, NSR.cznace))
        #collector.add((cznace_resource, SKOS.inScheme, SDMX_CODE.category))

    return map

def create_dimensions(collector: Graph):
    year = NS.year
    collector.add((year, RDF.type, RDFS.Property))
    collector.add((year, RDF.type, QB.DimensionProperty))
    collector.add((year, RDF.type, QB.CodedProperty))
    collector.add((year, RDFS.label, Literal("Rok", lang="cs")))
    collector.add((year, RDFS.label, Literal("Year", lang="en")))
    collector.add((year, RDFS.range, NSR.year))
    collector.add((year, QB.codeList, NSR.year))
    collector.add((year, QB.concept, SDMX_CONCEPT.timePeriod))

    waste_category = NS.waste_category
    collector.add((waste_category, RDF.type, RDFS.Property))
    collector.add((waste_category, RDF.type, OWL.Class))
    collector.add((waste_category, RDFS.label, Literal("Kategorie odpadu", lang="cs")))
    collector.add((waste_category, RDFS.label, Literal("Waste Category", lang="en")))

    stapro = NS.stapro
    collector.add((stapro, RDF.type, RDFS.Property))
    collector.add((stapro, RDF.type, QB.CodedProperty))
    collector.add((stapro, RDFS.label, Literal("Stapro", lang="cs")))
    collector.add((stapro, RDFS.label, Literal("Stapro", lang="en")))
    collector.add((stapro, RDFS.domain, waste_category))
    collector.add((stapro, RDFS.range, NSR.stapro))

    cznace = NS.cznace
    collector.add((cznace, RDF.type, RDFS.Property))
    collector.add((cznace, RDF.type, QB.CodedProperty))
    collector.add((cznace, RDFS.label, Literal("Cznace", lang="cs")))
    collector.add((cznace, RDFS.label, Literal("Cznace", lang="en")))
    collector.add((cznace, RDFS.domain, waste_category))
    collector.add((cznace, RDFS.range, NSR.cznace))

    region = NS.region
    collector.add((region, RDF.type, RDFS.Property))
    collector.add((region, RDF.type, OWL.Class))
    collector.add((region, RDFS.label, Literal("Kraj", lang="cs")))
    collector.add((region, RDFS.label, Literal("Region", lang="en")))
    
    region_name = NS.region_name
    collector.add((region_name, RDF.type, RDFS.Property))
    collector.add((region_name, RDF.type, QB.CodedProperty))
    collector.add((region_name, RDFS.label, Literal("Název kraje", lang="cs")))
    collector.add((region_name, RDFS.label, Literal("Region name", lang="en")))
    collector.add((region_name, RDFS.domain, region))
    collector.add((region_name, RDFS.range, NSR.region_name))
    collector.add((region_name, QB.concept, SDMX_CONCEPT.region))

    region_area = NS.region_area
    collector.add((region_area, RDF.type, RDFS.Property))
    collector.add((region_area, RDFS.label, Literal("Rozloha kraje", lang="cs")))
    collector.add((region_area, RDFS.label, Literal("Region area", lang="en")))
    collector.add((region_area, RDFS.domain, region))
    collector.add((region_area, RDFS.range, NSR.region_area))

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

def create_observations(collector: Graph, dataset, data: pd.DataFrame, map):
    for index, row in data.iterrows():
        resource = NSR["observation-" + str(index).zfill(3)]

        #observation = BNode()
        collector.add((resource, RDF.type, QB.Observation))
        collector.add((resource, QB.dataSet, dataset))
        
        collector.add((resource, NS.year, NSR[f"year/{row['year']}"]))

        # Dimension: Waste Category
        waste_category = BNode()
        collector.add((resource, NS.waste_category, waste_category))
        key = 'STA::' + str(row['stapro'])
        collector.add((waste_category, NS.stapro, NSR[f"stapro/{map[key]}"]))
        key2 = 'CZN::' + str(row['cznace'])
        collector.add((waste_category, NS.cznace, NSR[f"cznace/{map[key2]}"]))
        
        # Dimension: Region
        region = BNode()
        collector.add((resource, NS.region, region))
        key3 = 'REG::' + str(row['region_name'])
        collector.add((region, NS.region_name, NSR[f"region_name/{map[key3]}"]))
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
