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

NSP = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046/provenance#")
NSR = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046/resources/")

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
    
    dim_regions = NSP.DimRegions
    collector.add((dim_regions, RDF.type, PROV.Entity))
    collector.add((dim_regions, PROV.wasGeneratedBy, NSP.ApacheAirflowActivity))
    collector.add((dim_regions, PROV.wasDerivedFrom, NSP.DatasetRegions))
    collector.add((dim_regions, PROV.wasAttributedTo, NSP.PavelKoupil))
    

def create_agents(collector: Graph):
    apache_airflow = NSP.ApacheAirflow
    collector.add((apache_airflow, RDF.type, PROV.Agent)) #SoftwareAgent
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
    

def create_activities(collector: Graph):
    airflow_activity = NSP.ApacheAirflowActivity
    collector.add((airflow_activity, RDF.type, PROV.Activity))
    collector.add((airflow_activity, PROV.startedAtTime, Literal("2024-03-25T12:00:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.endedAtTime, Literal("2024-03-25T12:01:00", datatype=XSD.dateTime)))
    collector.add((airflow_activity, PROV.used, NSP.DatasetRegions))
    collector.add((airflow_activity, PROV.wasAssociatedWith, NSP.ApacheAirflow))
    
    

def create_prov_data(output_path = "."):
    prov_data = get_prov_data()
    prov_data.serialize(format="trig", destination = "regions.trig")


if __name__ == "__main__":
    create_prov_data()