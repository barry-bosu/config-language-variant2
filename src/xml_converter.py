"""Convert configuration values into XML."""

import xml.etree.ElementTree as ET


def append_value(element, value):
    """Recursively convert a configuration value to XML."""
    if isinstance(value, dict):
        for key, item in value.items():
            child = ET.SubElement(element, key)
            append_value(child, item)

    elif isinstance(value, list):
        for item in value:
            child = ET.SubElement(element, "item")
            append_value(child, item)

    else:
        element.text = str(value)


def to_xml(value):
    """Generate a formatted XML document."""
    root = ET.Element("config")
    append_value(root, value)
    ET.indent(root, space="    ")

    return ET.tostring(
        root,
        encoding="unicode",
        xml_declaration=True,
    )
