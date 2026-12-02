"""Parsers XML/HTML seguros (lxml) para os ficheiros do NAP, XSD e DGEG.

Desativa resolução de entidades externas, acessos de rede, leitura de DTD e
árvores sem limites (huge_tree) para impedir XXE, SSRF e entity/tree bombs.
"""
from lxml import etree, html


def safe_xml_parser():
    return etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        load_dtd=False,
        huge_tree=False,
    )


def safe_html_parser():
    return html.HTMLParser(
        no_network=True,
        huge_tree=False,
    )


def safe_parse_xml(path):
    return etree.parse(path, parser=safe_xml_parser())


def safe_parse_html(path):
    return html.parse(path, parser=safe_html_parser())


def safe_iterparse(path, *, events=('end',)):
    return etree.iterparse(
        path,
        events=events,
        resolve_entities=False,
        no_network=True,
        load_dtd=False,
        huge_tree=False,
    )
