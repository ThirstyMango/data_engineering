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

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, FOAF, XSD, PROV
import logging, sys

NS = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046#")

def create_prov_data() -> Graph:
    """
    Generate provenance data graph.

    Returns:
        Graph: RDFLib graph containing provenance data.
    """
    result = Graph()

    # Bind namespaces to prefixes
    result.bind("", NS)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)
    
    create_entities(result)
    create_agents(result)
    create_activities(result)
    
    return result


def create_entities(collector: Graph) -> None:
    """
    Create entities in the provenance data graph.

    Args:
        collector (Graph): The RDFLib graph to add entities to.
    """
    dataset_regions = NS.WebPageRegions
    collector.add((dataset_regions, RDF.type, PROV.Entity))
    collector.add((dataset_regions, PROV.wasAttributedTo, NS.Wikipedia))
    collector.add((dataset_regions, PROV.atLocation, Literal("https://cs.wikipedia.org/wiki/Kraje_v_Česku", datatype=XSD.anyURI)))
    
    dataset_population_2014 = NS.DatasetPopulation2014
    collector.add((dataset_population_2014, RDF.type, PROV.Entity))
    collector.add((dataset_population_2014, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2014, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/20549019/1504101.xlsx/013dd504-4f1d-455e-90b9-b51cbd2ee6a3?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2015 = NS.DatasetPopulation2015
    collector.add((dataset_population_2015, RDF.type, PROV.Entity))
    collector.add((dataset_population_2015, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2015, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/32906856/1604101.xlsx/1b3e6a67-f183-455f-84a2-bfb32f4d527d?version=1.2", datatype=XSD.anyURI)))

    dataset_population_2016 = NS.DatasetPopulation2016
    collector.add((dataset_population_2016, RDF.type, PROV.Entity))
    collector.add((dataset_population_2016, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2016, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/46120827/1704101.xlsx/c695bd78-0538-498e-bd0c-2d1329e0673e?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2017 = NS.DatasetPopulation2017
    collector.add((dataset_population_2017, RDF.type, PROV.Entity))
    collector.add((dataset_population_2017, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2017, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/61165702/1804101.xlsx/4f758002-78a6-4eba-be69-ae6277f376ad?version=1.5", datatype=XSD.anyURI)))

    dataset_population_2018 = NS.DatasetPopulation2018
    collector.add((dataset_population_2018, RDF.type, PROV.Entity))
    collector.add((dataset_population_2018, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2018, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/91195091/1904101.xlsx/77352eb9-2d15-4c73-b48c-9045236acde0?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2019 = NS.DatasetPopulation2019
    collector.add((dataset_population_2019, RDF.type, PROV.Entity))
    collector.add((dataset_population_2019, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2019, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/122245259/2004101.xlsx/e16c2895-cb69-44cc-ac91-fb7b7ee75d0c?version=1.5", datatype=XSD.anyURI)))

    dataset_population_2020 = NS.DatasetPopulation2020
    collector.add((dataset_population_2020, RDF.type, PROV.Entity))
    collector.add((dataset_population_2020, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2020, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/141845536/2104101.xlsx/93cb3e4c-0f2c-4de4-8a97-3c6116113de6?version=1.7", datatype=XSD.anyURI)))

    dataset_population_2021 = NS.DatasetPopulation2021
    collector.add((dataset_population_2021, RDF.type, PROV.Entity))
    collector.add((dataset_population_2021, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2021, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/164986141/2204101.xlsx/43b4ff20-55ce-4423-bb6a-c965c682e491?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2022 = NS.DatasetPopulation2022
    collector.add((dataset_population_2022, RDF.type, PROV.Entity))
    collector.add((dataset_population_2022, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_population_2022, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/190876467/2304101.xlsx/c8f1d7b9-6cd3-4c71-bcb7-0dc3f6e5bc9a?version=1.1", datatype=XSD.anyURI)))

    dataset_waste = NS.DatasetWaste
    collector.add((dataset_waste, RDF.type, PROV.Entity))
    collector.add((dataset_waste, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_waste, PROV.atLocation, Literal("https://www.czso.cz/documents/62353418/118474244/280040-19data112919.csv", datatype=XSD.anyURI)))

    dataset_expenses = NS.DatasetExpenses
    collector.add((dataset_expenses, RDF.type, PROV.Entity))
    collector.add((dataset_expenses, PROV.wasAttributedTo, NS.CzechStatisticalOffice))
    collector.add((dataset_expenses, PROV.atLocation, Literal("https://www.czso.cz/documents/62353418/198519024/280041-23data092923.csv", datatype=XSD.anyURI)))

    dim_regions = NS.DimRegions
    collector.add((dim_regions, RDF.type, PROV.Entity))
    collector.add((dim_regions, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((dim_regions, PROV.hadPrimarySource, NS.WebPageRegions))
    collector.add((dim_regions, PROV.wasAttributedTo, NS.PavelKoupil))

    dim_years = NS.DimYears
    collector.add((dim_years, RDF.type, PROV.Entity))
    collector.add((dim_years, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2014))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2015))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2016))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2017))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2018))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2019))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2020))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2021))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetPopulation2022))
    collector.add((dim_years, PROV.wasInfluencedBy, NS.DatasetWaste))
    collector.add((dim_years, PROV.hadPrimarySource, NS.DatasetExpenses))
    collector.add((dim_years, PROV.wasAttributedTo, NS.PavelKoupil))

    dim_waste_categories = NS.DimWasteCategories
    collector.add((dim_waste_categories, RDF.type, PROV.Entity))
    collector.add((dim_waste_categories, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((dim_waste_categories, PROV.hadPrimarySource, NS.DatasetWaste))
    collector.add((dim_waste_categories, PROV.wasAttributedTo, NS.PavelKoupil))

    fact_waste_population = NS.FactWastePopulation
    collector.add((fact_waste_population, RDF.type, PROV.Entity))
    collector.add((fact_waste_population, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2014))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2015))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2016))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2017))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2018))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2019))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2020))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2021))
    collector.add((fact_waste_population, PROV.wasInfluencedBy, NS.DatasetPopulation2022))
    collector.add((fact_waste_population, PROV.hadPrimarySource, NS.DatasetWaste))
    collector.add((fact_waste_population, PROV.wasAttributedTo, NS.PavelKoupil))

    dim_expenses_categories = NS.DimExpensesCategories
    collector.add((dim_expenses_categories, RDF.type, PROV.Entity))
    collector.add((dim_expenses_categories, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((dim_expenses_categories, PROV.hadPrimarySource, NS.DatasetExpenses))
    collector.add((dim_expenses_categories, PROV.wasAttributedTo, NS.PavelKoupil))

    fact_expenses = NS.FactExpenses
    collector.add((fact_expenses, RDF.type, PROV.Entity))
    collector.add((fact_expenses, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((fact_expenses, PROV.hadPrimarySource, NS.DatasetExpenses))
    collector.add((fact_expenses, PROV.wasAttributedTo, NS.PavelKoupil))
    

def create_agents(collector: Graph) -> None:
    """
    Create agents in the provenance data graph.

    Args:
        collector (Graph): The RDFLib graph to add agents to.
    """
    apache_airflow = NS.ApacheAirflow
    collector.add((apache_airflow, RDF.type, PROV.SoftwareAgent))
    collector.add((apache_airflow, RDF.type, PROV.Agent))
    collector.add((apache_airflow, PROV.actedOnBehalfOf, NS.PavelKoupil))
    collector.add((apache_airflow, FOAF.name, Literal("Apache Airflow", lang="en")))
    
    author = NS.PavelKoupil
    collector.add((author, RDF.type, PROV.Person))
    collector.add((author, RDF.type, PROV.Agent))
    collector.add((author, PROV.actedOnBehalfOf, NS.MFF_UK))
    collector.add((author, FOAF.givenName, Literal("Ing. Pavel Koupil, Ph.D.", lang="cs")))
    collector.add((author, FOAF.mbox, URIRef("mailto:pavel.koupil@matfyz.cuni.cz")))
    collector.add((author, FOAF.homepage, Literal("https://www.ksi.mff.cuni.cz/~koupil/", datatype=XSD.anyURI)))
    
    organization = NS.MFF_UK
    collector.add((organization, RDF.type, PROV.Organization))
    collector.add((organization, RDF.type, PROV.Agent))
    collector.add((organization, FOAF.name, Literal("Matematicko-fyzikální fakulta, Univerzita Karlova", lang="cs")))
    collector.add((organization, FOAF.schoolHomepage, Literal("https://www.mff.cuni.cz/", datatype=XSD.anyURI)))
    
    wikipedia = NS.Wikipedia
    collector.add((wikipedia, RDF.type, PROV.Organization))
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("Wikipedia, The Free Encyclopedia", lang="en")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://en.wikipedia.org/wiki/Main_Page", datatype=XSD.anyURI)))

    wikipedia = NS.CzechStatisticalOffice
    collector.add((wikipedia, RDF.type, PROV.Organization))
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("Czech Statistical Office", lang="en")))
    collector.add((wikipedia, FOAF.name, Literal("Český statistický úřad", lang="cs")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://www.czso.cz/", datatype=XSD.anyURI)))
    

def create_activities(collector: Graph) -> None:
    """
    Create activities in the provenance data graph.

    Args:
        collector (Graph): The RDFLib graph to add activities to.
    """
    airflow_activity = NS.ApacheAirflowActivity
    collector.add((airflow_activity, RDF.type, PROV.Activity))
    collector.add((airflow_activity, PROV.startedAtTime, Literal("2024-03-25T12:00:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.endedAtTime, Literal("2024-03-25T12:01:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.used, NS.WebPageRegions))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2014))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2015))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2016))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2017))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2018))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2019))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2020))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2021))
    collector.add((airflow_activity, PROV.used, NS.DatasetPopulation2022))
    collector.add((airflow_activity, PROV.used, NS.DatasetWaste))
    collector.add((airflow_activity, PROV.used, NS.DatasetExpenses))
    collector.add((airflow_activity, PROV.wasAssociatedWith, NS.ApacheAirflow))
    

if __name__ == "__main__":
    if len(sys.argv) != 2:
        logging.error("Usage: python script.py <output_file_path>")
        sys.exit(1)
    
    prov_data = create_prov_data()
    prov_data.serialize(format="trig", destination=sys.argv[1])