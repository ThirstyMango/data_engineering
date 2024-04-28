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

from rdflib import Graph, BNode, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD, DCAT, DCTERMS, FOAF, RDFS
import logging, sys

NDBI = Namespace("https://ksi.mff.cuni.cz/~koupil/232-NDBI046/resources")
EUROVOC = Namespace("http://eurovoc.europa.eu/")
EUA = Namespace("http://publications.europa.eu/resource/authority/")
VCARD = Namespace("https://www.w3.org/TR/vcard-rdf/")

def create_catalog_description() -> Graph:
    result = Graph()
    result.bind("ndbi", NDBI)
    result.bind("rdf", RDF)
    result.bind("xsd", XSD)
    
    create_catalog(result)
    create_publisher(result)
    create_dataset(result)
    create_creator(result)
    create_distributions(result)
    
    return result

def create_catalog(collector: Graph) -> None:
    catalog = NDBI.Catalog
    collector.add((catalog, RDF.type, DCAT.Catalog))
    collector.add((catalog, DCAT.dataset, NDBI.WasteDataset))

    # Provenance metadata
    collector.add((catalog, DCTERMS.publisher, NDBI.Publisher))

    # Domain metadata
    collector.add((catalog, DCTERMS.title, Literal("NDBI046 Data Catalog 2023/2024", lang="en")))
    collector.add((catalog, DCTERMS.title, Literal("NDBI046 Datový katalog 2023/2024", lang="cs")))
    collector.add((catalog, RDFS.label, Literal("NDBI046 Data Catalog 2023/2024", lang="en")))
    collector.add((catalog, RDFS.label, Literal("NDBI046 Datový katalog 2023/2024", lang="cs")))

    # Business metadata
    
    ### collector.add((catalog, FOAF.homepage, Literal("https://www.ksi.mff.cuni.cz/~koupil/232-NDBI046/catalog/", datatype=XSD.anyURI)))
    ### collector.add((catalog, DCTERMS.language, URIRef("http://id.loc.gov/vocabulary/iso639-1/cs")))


def create_publisher(collector: Graph) -> None:
    publisher = NDBI.Publisher
    collector.add((publisher, RDF.type, FOAF.Organization))
    collector.add((publisher, RDFS.label, Literal("Faculty of Mathematics and Physics, Charles University in Prague", lang="en")))
    collector.add((publisher, RDFS.label, Literal("Matematicko-fyzikální fakulta, Karlova univerzita", lang="cs")))
    collector.add((publisher, FOAF.homepage, Literal("https://www.mff.cuni.cz/", datatype=XSD.anyURI)))


def create_dataset(collector: Graph) -> None:
    waste_dataset = NDBI.WasteDataset
    collector.add((waste_dataset, RDF.type, DCAT.Dataset))
    collector.add((waste_dataset, DCAT.distribution, NDBI.WasteDatasetCSV))
    collector.add((waste_dataset, DCAT.distribution, NDBI.WasteDatasetTTL))

    # Provenance metadata
    collector.add((waste_dataset, DCTERMS.publisher, NDBI.PavelKoupil))
    collector.add((waste_dataset, DCTERMS.creator, NDBI.PavelKoupil))
    collector.add((waste_dataset, DCTERMS.issued, Literal("2024-03-25T12:00:00", datatype=XSD.dateTime)))
    collector.add((waste_dataset, DCTERMS.modified, Literal("2024-04-29T10:40:00", datatype=XSD.dateTime)))

    contact_point = BNode()
    collector.add((waste_dataset, DCAT.contactPoint, contact_point))
    collector.add((contact_point, RDF.type, VCARD.Organization))
    collector.add((contact_point, VCARD.fn, Literal("Assistant professor", lang="en")))
    collector.add((contact_point, VCARD.hasEmail, URIRef("mailto:pavel.koupil@matfyz.cuni.cz")))

    # Domain metadata
    collector.add((waste_dataset, DCTERMS.title, Literal("Waste production in the Czech Republic by waste source and region from 2014 to 2022", lang="en")))
    collector.add((waste_dataset, DCTERMS.title, Literal("Produkce odpadů v České republice podle zdrojů odpadů a regionů v letech 2014 až 2022", lang="cs")))
    collector.add((waste_dataset, DCAT.keyword, Literal("waste", lang="en")))
    collector.add((waste_dataset, DCAT.keyword, Literal("regions", lang="en")))
    collector.add((waste_dataset, DCAT.keyword, Literal("population", lang="en")))
    collector.add((waste_dataset, DCAT.keyword, Literal("odpad", lang="cs")))
    collector.add((waste_dataset, DCAT.keyword, Literal("kraje", lang="cs")))
    collector.add((waste_dataset, DCAT.keyword, Literal("obyvatelstvo", lang="cs")))
    collector.add((waste_dataset, DCAT.theme, EUROVOC["4259"]))
    collector.add((waste_dataset, DCAT.theme, EUROVOC["4259"]))
    collector.add((waste_dataset, DCAT.theme, EUROVOC["4259"]))
    collector.add((waste_dataset, DCTERMS.spatial, EUA["country/CZE"]))

    periodOfTime = BNode()
    collector.add((waste_dataset, DCTERMS.temporal, periodOfTime))
    collector.add((periodOfTime, RDF.type, DCTERMS.PeriodOfTime))
    collector.add((periodOfTime, DCAT.startDate, Literal("2024-01-01", datatype=XSD.date)))
    collector.add((periodOfTime, DCAT.endDate, Literal("2022-12-31", datatype=XSD.date)))
    

    ### collector.add((waste_dataset, DCTERMS.accrualPeriodicity, EUA["frequency/ANNUAL"])) 
    ### collector.add((waste_dataset, DCTERMS.language, URIRef("http://id.loc.gov/vocabulary/iso639-1/cs")))


def create_creator(collector: Graph) -> None:
    creator = NDBI.PavelKoupil
    collector.add((creator, RDF.type, FOAF.Person))
    collector.add((creator, FOAF.givenName, Literal("Ing. Pavel Koupil, Ph.D.", lang="cs")))
    collector.add((creator, FOAF.mbox, URIRef("mailto:pavel.koupil@matfyz.cuni.cz")))
    collector.add((creator, FOAF.homepage, Literal("https://www.ksi.mff.cuni.cz/~koupil/", datatype=XSD.anyURI)))


def create_distributions(collector: Graph) -> None:
    csv_distribution = NDBI.WasteDatasetCSV
    collector.add((csv_distribution, RDF.type, DCAT.Distribution))

    # Technical metadata
    collector.add((csv_distribution, DCAT.accessURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_dataset.csv")))
    collector.add((csv_distribution, DCAT.downloadURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_dataset.csv")))
    collector.add((csv_distribution, DCAT.mediaType, URIRef("https://www.iana.org/assignments/media-types/text/csv")))
    collector.add((csv_distribution, DCAT.byteSize, Literal("90962", datatype=XSD.nonNegativeInteger)))

    # Domain metadata
    collector.add((csv_distribution, DCTERMS.title, Literal("CSV Distribution of 'Waste production in the Czech Republic by waste source and region from 2014 to 2022' Dataset", lang="en")))
    collector.add((csv_distribution, DCTERMS.title, Literal("CSV distribuce datové sady 'Produkce odpadů v České republice podle zdrojů odpadů a regionů v letech 2014 až 2022'", lang="cs")))

    ttl_distribution = NDBI.WasteDatasetTTL
    collector.add((ttl_distribution, RDF.type, DCAT.Distribution))

    # Technical metadata
    collector.add((ttl_distribution, DCAT.accessURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_cube.ttl")))
    collector.add((ttl_distribution, DCAT.downloadURL, URIRef("https://gitlab.mff.cuni.cz/contosp/ndbi046/-/blob/master/class10/waste_cube.ttl")))
    collector.add((ttl_distribution, DCAT.mediaType, URIRef("https://www.iana.org/assignments/media-types/text/turtle")))
    collector.add((ttl_distribution, DCAT.byteSize, Literal("262534", datatype=XSD.nonNegativeInteger)))

    # Domain metadata
    collector.add((ttl_distribution, DCTERMS.title, Literal("RDF turtle Distribution of 'Waste production in the Czech Republic by waste source and region from 2014 to 2022' Dataset", lang="en")))
    collector.add((ttl_distribution, DCTERMS.title, Literal("RDF turtle distribuce datové sady 'Produkce odpadů v České republice podle zdrojů odpadů a regionů v letech 2014 až 2022'", lang="cs")))

    ### TODO: license, accessRights to datasets and distributions (i.e., business metadata)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        logging.error("Usage: python script.py <output_file_path>")
        sys.exit(1)
    
    data_catalog = create_catalog_description()
    data_catalog.serialize(format="turtle", destination=sys.argv[1])