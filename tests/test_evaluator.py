"""Tests for constant evaluation and arithmetic operations."""

import pytest
from lark.exceptions import VisitError

from src.parser import parse_config
from src.evaluator import evaluate_config


@pytest.mark.parametrize(
    "source, expected",
    [
        ("[+ 2 3]", 5),
        ("[max 10 25 15]", 25),
        ("global base = 10 [+ base 5]", 15),
        ("global x = 7 [max x 12]", 12),
        ("[+ [+ 2 3] 4]", 9),
        ("[max [+ 2 3] 10]", 10),
        ("global x = 5 global y = [+ x 3] [+ y 2]", 10),
        ("struct {total = [+ 5 10]}", {"total": 15}),
        ("'([+ 2 3] [max 4 8])", [5, 8]),
    ],
)
def test_expressions(source, expected):
    """Check arithmetic and constant expressions."""
    assert evaluate_config(parse_config(source)) == expected


@pytest.mark.parametrize(
    "source, message",
    [
        ("[+ unknown 5]", "Undefined constant"),
        ("global x = 1 global x = 2 [+ x 1]", "Duplicate constant"),
        ("struct {a = 1, a = 2}", "Duplicate key"),
        ("[+ '(1 2) 3]", "Numeric operands"),
        ("[max struct {a = 1} 3]", "Numeric operands"),
    ],
)
def test_evaluation_errors(source, message):
    """Check invalid constant expressions."""
    with pytest.raises(VisitError, match=message):
        evaluate_config(parse_config(source))


def test_constant_isolation():
    """Ensure constants are not shared between configurations."""
    evaluate_config(parse_config("global x = 10 [+ x 1]"))

    with pytest.raises(VisitError, match="Undefined constant"):
        evaluate_config(parse_config("[+ x 1]"))
