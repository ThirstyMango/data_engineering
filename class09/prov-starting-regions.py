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
    
    dim_regions = NS.DimRegions
    collector.add((dim_regions, RDF.type, PROV.Entity))
    collector.add((dim_regions, PROV.wasGeneratedBy, NS.ApacheAirflowActivity))
    collector.add((dim_regions, PROV.wasDerivedFrom, NS.WebPageRegions))
    collector.add((dim_regions, PROV.wasAttributedTo, NS.PavelKoupil))
    

def create_agents(collector: Graph) -> None:
    """
    Create agents in the provenance data graph.

    Args:
        collector (Graph): The RDFLib graph to add agents to.
    """
    apache_airflow = NS.ApacheAirflow
    collector.add((apache_airflow, RDF.type, PROV.Agent)) #SoftwareAgent
    collector.add((apache_airflow, PROV.actedOnBehalfOf, NS.PavelKoupil))
    collector.add((apache_airflow, FOAF.name, Literal("Apache Airflow", lang="en")))
    
    author = NS.PavelKoupil
    collector.add((author, RDF.type, PROV.Agent))
    collector.add((author, PROV.actedOnBehalfOf, NS.MFF_UK))
    collector.add((author, FOAF.givenName, Literal("Ing. Pavel Koupil, Ph.D.", lang="cs")))
    collector.add((author, FOAF.mbox, URIRef("mailto:pavel.koupil@matfyz.cuni.cz")))
    collector.add((author, FOAF.homepage, Literal("https://www.ksi.mff.cuni.cz/~koupil/", datatype=XSD.anyURI)))
    
    organization = NS.MFF_UK
    collector.add((organization, RDF.type, PROV.Agent))
    collector.add((organization, FOAF.name, Literal("Matematicko-fyzikální fakulta, Univerzita Karlova", lang="cs")))
    collector.add((organization, FOAF.schoolHomepage, Literal("https://www.mff.cuni.cz/", datatype=XSD.anyURI)))
    
    wikipedia = NS.Wikipedia
    collector.add((wikipedia, RDF.type, PROV.Agent))
    collector.add((wikipedia, FOAF.name, Literal("Wikipedia, The Free Encyclopedia", lang="en")))
    collector.add((wikipedia, FOAF.homepage, Literal("https://en.wikipedia.org/wiki/Main_Page", datatype=XSD.anyURI)))
    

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
    collector.add((airflow_activity, PROV.wasAssociatedWith, NS.ApacheAirflow))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        logging.error("Usage: python script.py <output_file_path>")
        sys.exit(1)
    
    prov_data = create_prov_data()
    prov_data.serialize(format="trig", destination=sys.argv[1])