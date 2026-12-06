"""Command-line interface for the configuration translator."""

import sys

from lark.exceptions import UnexpectedInput, VisitError

from src.parser import parse_config
from src.evaluator import evaluate_config
from src.xml_converter import to_xml


def main():
    """Read configuration from stdin and write XML to stdout."""
    try:
        source = sys.stdin.read()
        tree = parse_config(source)
        value = evaluate_config(tree)
        print(to_xml(value))

    except UnexpectedInput as error:
        print(
            f"Syntax error: {error}",
            file=sys.stderr,
        )
        return 1

    except VisitError as error:
        print(
            f"Evaluation error: {error.orig_exc}",
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
