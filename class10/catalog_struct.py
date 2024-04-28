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
from rdflib.namespace import RDF, XSD, DCAT
import logging, sys

NDBI = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046/resources")

def create_catalog_description() -> Graph:
    result = Graph()
    result.bind("ndbi", NDBI)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)
    
    create_catalog(result)
    create_dataset(result)
    create_distributions(result)
    
    return result

def create_catalog(collector: Graph) -> None:
    catalog = NDBI.Catalog
    collector.add((catalog, RDF.type, DCAT.Catalog))
    collector.add((catalog, DCAT.dataset, NDBI.WasteDataset))



def create_dataset(collector: Graph) -> None:
    waste_dataset = NDBI.WasteDataset
    collector.add((waste_dataset, RDF.type, DCAT.Dataset))
    collector.add((waste_dataset, DCAT.distribution, NDBI.WasteDatasetCSV))
    collector.add((waste_dataset, DCAT.distribution, NDBI.WasteDatasetTTL))


def create_distributions(collector: Graph) -> None:
    csv_distribution = NDBI.WasteDatasetCSV
    collector.add((csv_distribution, RDF.type, DCAT.Distribution))

    # Technical metadata
    collector.add((csv_distribution, DCAT.accessURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_dataset.csv")))
    collector.add((csv_distribution, DCAT.downloadURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_dataset.csv")))
    collector.add((csv_distribution, DCAT.mediaType, URIRef("https://www.iana.org/assignments/media-types/text/csv")))
    collector.add((csv_distribution, DCAT.byteSize, Literal("90962", datatype=XSD.nonNegativeInteger)))

    ttl_distribution = NDBI.WasteDatasetTTL
    collector.add((ttl_distribution, RDF.type, DCAT.Distribution))

    # Technical metadata
    collector.add((ttl_distribution, DCAT.accessURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_cube.ttl")))
    collector.add((ttl_distribution, DCAT.downloadURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_cube.ttl")))
    collector.add((ttl_distribution, DCAT.mediaType, URIRef("https://www.iana.org/assignments/media-types/text/turtle")))
    collector.add((ttl_distribution, DCAT.byteSize, Literal("262534", datatype=XSD.nonNegativeInteger)))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        logging.error("Usage: python script.py <output_file_path>")
        sys.exit(1)
    
    data_catalog = create_catalog_description()
    data_catalog.serialize(format="turtle", destination=sys.argv[1])