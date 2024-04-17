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

from rdflib import Graph, Literal, Namespace, URIRef, BNode
from rdflib.namespace import RDF, FOAF, XSD, PROV

NSP = Namespace("https://ndbi046.pavel.koupil/provenance#")
NSR = Namespace("https://ndbi046.pavel.koupil/resources/")

def get_prov_data() -> Graph:
    result = Graph()

    # Bind namespaces to prefixes
    result.bind("ndbi-p", NSP)
    result.bind("ndbi-r", NSR)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)
    
    create_entities(result)
    create_agents(result)
    create_activities(result)
    
    return result


def create_entities(collector: Graph):
    dataset_regions = NSR.DatasetRegions
    collector.add((dataset_regions, RDF.type, PROV.Entity))
    collector.add((dataset_regions, PROV.wasAttributedTo, NSP.Wikipedia))
    collector.add((dataset_regions, PROV.atLocation, Literal("https://cs.wikipedia.org/wiki/Kraje_v_Česku", datatype=XSD.anyURI)))
    
    dataset_population_2014 = NSR.DatasetPopulation2014
    collector.add((dataset_population_2014, RDF.type, PROV.Entity))
    collector.add((dataset_population_2014, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2014, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/20549019/1504101.xlsx/013dd504-4f1d-455e-90b9-b51cbd2ee6a3?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2015 = NSR.DatasetPopulation2015
    collector.add((dataset_population_2015, RDF.type, PROV.Entity))
    collector.add((dataset_population_2015, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2015, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/32906856/1604101.xlsx/1b3e6a67-f183-455f-84a2-bfb32f4d527d?version=1.2", datatype=XSD.anyURI)))

    dataset_population_2016 = NSR.DatasetPopulation2016
    collector.add((dataset_population_2016, RDF.type, PROV.Entity))
    collector.add((dataset_population_2016, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2016, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/46120827/1704101.xlsx/c695bd78-0538-498e-bd0c-2d1329e0673e?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2017 = NSR.DatasetPopulation2017
    collector.add((dataset_population_2017, RDF.type, PROV.Entity))
    collector.add((dataset_population_2017, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2017, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/61165702/1804101.xlsx/4f758002-78a6-4eba-be69-ae6277f376ad?version=1.5", datatype=XSD.anyURI)))

    dataset_population_2018 = NSR.DatasetPopulation2018
    collector.add((dataset_population_2018, RDF.type, PROV.Entity))
    collector.add((dataset_population_2018, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2018, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/91195091/1904101.xlsx/77352eb9-2d15-4c73-b48c-9045236acde0?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2019 = NSR.DatasetPopulation2019
    collector.add((dataset_population_2019, RDF.type, PROV.Entity))
    collector.add((dataset_population_2019, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2019, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/122245259/2004101.xlsx/e16c2895-cb69-44cc-ac91-fb7b7ee75d0c?version=1.5", datatype=XSD.anyURI)))

    dataset_population_2020 = NSR.DatasetPopulation2020
    collector.add((dataset_population_2020, RDF.type, PROV.Entity))
    collector.add((dataset_population_2020, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2020, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/141845536/2104101.xlsx/93cb3e4c-0f2c-4de4-8a97-3c6116113de6?version=1.7", datatype=XSD.anyURI)))

    dataset_population_2021 = NSR.DatasetPopulation2021
    collector.add((dataset_population_2021, RDF.type, PROV.Entity))
    collector.add((dataset_population_2021, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2021, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/164986141/2204101.xlsx/43b4ff20-55ce-4423-bb6a-c965c682e491?version=1.3", datatype=XSD.anyURI)))

    dataset_population_2022 = NSR.DatasetPopulation2022
    collector.add((dataset_population_2022, RDF.type, PROV.Entity))
    collector.add((dataset_population_2022, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_population_2022, PROV.atLocation, Literal("https://www.czso.cz/documents/10180/190876467/2304101.xlsx/c8f1d7b9-6cd3-4c71-bcb7-0dc3f6e5bc9a?version=1.1", datatype=XSD.anyURI)))

    dataset_waste = NSR.DatasetWaste
    collector.add((dataset_waste, RDF.type, PROV.Entity))
    collector.add((dataset_waste, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_waste, PROV.atLocation, Literal("https://www.czso.cz/documents/62353418/118474244/280040-19data112919.csv", datatype=XSD.anyURI)))

    dataset_expenses = NSR.DatasetExpenses
    collector.add((dataset_expenses, RDF.type, PROV.Entity))
    collector.add((dataset_expenses, PROV.wasAttributedTo, NSP.CzechStatisticalOffice))
    collector.add((dataset_expenses, PROV.atLocation, Literal("https://www.czso.cz/documents/62353418/198519024/280041-23data092923.csv", datatype=XSD.anyURI)))

    dim_regions = NSP.DimRegions
    collector.add((dim_regions, RDF.type, PROV.Entity))
    collector.add((dim_regions, PROV.wasGeneratedBy, NSP.ApacheAirflowActivity))
    collector.add((dim_regions, PROV.wasDerivedFrom, NSP.DatasetRegions))
    collector.add((dim_regions, PROV.wasAttributedTo, NSP.PavelKoupil))

    dim_years = NSP.DimYears
    collector.add((dim_years, RDF.type, PROV.Entity))
    collector.add((dim_years, PROV.wasGeneratedBy, NSP.ApacheAirflowActivity))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2014))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2015))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2016))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2017))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2018))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2019))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2020))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2021))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2022))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetWaste))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetExpenses))
    collector.add((dim_years, PROV.wasAttributedTo, NSP.PavelKoupil))

    dim_waste_categories = NSP.DimWasteCategories
    collector.add((dim_waste_categories, RDF.type, PROV.Entity))
    collector.add((dim_waste_categories, PROV.wasGeneratedBy, NSP.ApacheAirflowActivity))
    collector.add((dim_waste_categories, PROV.wasDerivedFrom, NSP.DatasetWaste))
    collector.add((dim_waste_categories, PROV.wasAttributedTo, NSP.PavelKoupil))

    fact_waste_population = NSP.FactWastePopulation
    collector.add((fact_waste_population, RDF.type, PROV.Entity))
    collector.add((fact_waste_population, PROV.wasGeneratedBy, NSP.ApacheAirflowActivity))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2014))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2015))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2016))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2017))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2018))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2019))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2020))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2021))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2022))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetWaste))
    collector.add((fact_waste_population, PROV.wasAttributedTo, NSP.PavelKoupil))

    dim_expenses_categories = NSP.DimExpensesCategories
    collector.add((dim_expenses_categories, RDF.type, PROV.Entity))
    collector.add((dim_expenses_categories, PROV.wasGeneratedBy, NSP.ApacheAirflowActivity))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetExpenses))
    collector.add((dim_expenses_categories, PROV.wasAttributedTo, NSP.PavelKoupil))

    fact_expenses = NSP.FactExpenses
    collector.add((fact_expenses, RDF.type, PROV.Entity))
    collector.add((fact_expenses, PROV.wasGeneratedBy, NSP.ApacheAirflowActivity))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetExpenses))
    collector.add((fact_expenses, PROV.wasAttributedTo, NSP.PavelKoupil))
    

def create_agents(collector: Graph):
    apache_airflow = NSP.ApacheAirflow
    collector.add((apache_airflow, RDF.type, PROV.SoftwareAgent)) #SoftwareAgent
    collector.add((apache_airflow, PROV.actedOnBehalfOf, NSP.PavelKoupil))
    #collector.add((apache_airflow, PROV.atLocation, URIRef("file://TODO")))
    
    author = NSP.PavelKoupil
    collector.add((author, RDF.type, FOAF.Person))
    collector.add((author, RDF.type, PROV.Agent))
    collector.add((author, PROV.actedOnBehalfOf, NSP.MFF_UK))
    collector.add((author, FOAF.name, Literal("Ing. Pavel Koupil, Ph.D.", lang="cs")))
    collector.add((author, FOAF.mbox, URIRef("mailto:pavel.koupil@matfyz.cuni.cz")))
    collector.add((author, FOAF.homepage, Literal("https://www.ksi.mff.cuni.cz/~koupil/", datatype=XSD.anyURI)))
    
    organization = NSP.MFF_UK
    collector.add((organization, RDF.type, FOAF.Organization))
    collector.add((organization, RDF.type, PROV.Agent))
    collector.add((organization, FOAF.name, Literal("Matematicko-fyzikální fakulta, Univerzita Karlova", lang="cs")))
    collector.add((organization, FOAF.schoolHomepage, Literal("https://www.mff.cuni.cz/", datatype=XSD.anyURI)))
    
    wikipedia = NSP.Wikipedia
    collector.add((wikipedia, RDF.type, FOAF.Organization))
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("Wikipedia, The Free Encyclopedia", lang="en")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://en.wikipedia.org/wiki/Main_Page", datatype=XSD.anyURI)))

    wikipedia = NSP.CzechStatisticalOffice
    collector.add((wikipedia, RDF.type, FOAF.Organization))
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("Czech Statistical Office", lang="en")))
    collector.add((wikipedia, FOAF.name, Literal("Český statistický úřad", lang="cs")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://www.czso.cz/", datatype=XSD.anyURI)))
    

def create_activities(collector: Graph):
    airflow_activity = NSP.ApacheAirflowActivity
    collector.add((airflow_activity, RDF.type, PROV.Activity))
    collector.add((airflow_activity, PROV.startedAtTime, Literal("2024-03-25T12:00:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.endedAtTime, Literal("2024-03-25T12:01:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.used, NSP.DatasetRegions))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2014))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2015))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2016))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2017))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2018))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2019))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2020))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2021))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetPopulation2022))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetWaste))
    collector.add((dim_years, PROV.wasDerivedFrom, NSP.DatasetExpenses))
    collector.add((airflow_activity, PROV.wasAssociatedWith, NSP.ApacheAirflow))
    

def create_prov_data(output_path = "."):
    prov_data = get_prov_data()
    prov_data.serialize(format="trig", destination = "etl.trig")


if __name__ == "__main__":
    create_prov_data()