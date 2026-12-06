"""Tests for the configuration language parser."""

import pytest
from lark.exceptions import UnexpectedInput

from src.parser import parse_config
from src.evaluator import evaluate_config


@pytest.mark.parametrize(
    "source, expected",
    [
        ("123", 123),
        ("'(1 2 3)", [1, 2, 3]),
        ("'()", []),
        ("struct {}", {}),
        ("struct {port = 8080}", {"port": 8080}),
        ("; comment\n42", 42),
        ("/* first\nsecond */ 42", 42),
        ("struct {server_1 = 10}", {"server_1": 10}),
        ("struct {port = 80,}", {"port": 80}),
    ],
)
def test_valid_syntax(source, expected):
    """Check valid language constructions."""
    assert evaluate_config(parse_config(source)) == expected


def test_nested_structures():
    """Check arrays and dictionaries nested together."""
    source = "struct {data = '(1 struct {x = 2} '(3 4))}"
    expected = {"data": [1, {"x": 2}, [3, 4]]}

    assert evaluate_config(parse_config(source)) == expected


@pytest.mark.parametrize(
    "source",
    [
        "0",
        "-10",
        "01",
        "3.14",
        "struct {port = }",
        "struct {port = 80",
        "struct {_port = 80}",
        "struct {1port = 80}",
        "struct {a = 1 b = 2}",
        "'(1 2",
        "'(1, 2)",
        "/* unclosed comment",
        "",
    ],
)
def test_invalid_syntax(source):
    """Check rejection of invalid syntax."""
    with pytest.raises(UnexpectedInput):
        parse_config(source)
