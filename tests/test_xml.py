"""Tests for XML generation."""

import xml.etree.ElementTree as ET

from src.xml_converter import to_xml


def test_number():
    """Convert an integer to XML."""
    root = ET.fromstring(to_xml(123))

    assert root.tag == "config"
    assert root.text == "123"


def test_array():
    """Convert an array to XML."""
    root = ET.fromstring(to_xml([1, 2, 3]))

    assert [item.text for item in root] == ["1", "2", "3"]
    assert all(item.tag == "item" for item in root)


def test_dictionary():
    """Convert a dictionary to XML."""
    root = ET.fromstring(to_xml({"port": 8080, "timeout": 30}))

    assert root.findtext("port") == "8080"
    assert root.findtext("timeout") == "30"


def test_nested_xml():
    """Convert nested configuration values to XML."""
    value = {"server": {"ports": [80, 443]}}
    root = ET.fromstring(to_xml(value))

    ports = root.findall("server/ports/item")

    assert [port.text for port in ports] == ["80", "443"]


def test_empty_structures():
    """Convert empty arrays and dictionaries."""
    assert len(ET.fromstring(to_xml([]))) == 0
    assert len(ET.fromstring(to_xml({}))) == 0


def test_xml_declaration():
    """Check the XML declaration."""
    assert to_xml(10).startswith("<?xml")
