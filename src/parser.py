"""Syntax parser for the configuration language."""

from pathlib import Path

from lark import Lark


GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")

PARSER = Lark.open(
    str(GRAMMAR_PATH),
    parser="lalr",
    start="start",
    maybe_placeholders=False,
)


def parse_config(source):
    """Parse configuration text and return its syntax tree."""
    return PARSER.parse(source)
