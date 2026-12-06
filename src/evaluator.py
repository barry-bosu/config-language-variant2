"""Evaluate configuration values and constant expressions."""

from lark import Transformer, v_args


@v_args(inline=True)
class ConfigEvaluator(Transformer):
    """Transform syntax trees into Python values."""

    def __init__(self):
        """Initialize the constant table."""
        super().__init__()
        self.constants = {}

    def number(self, token):
        """Convert a numeric token into an integer."""
        return int(token)

    def array(self, *values):
        """Build an array from its elements."""
        return list(values)

    def pair(self, name, value):
        """Build a dictionary entry."""
        return str(name), value

    def dictionary(self, *pairs):
        """Build a dictionary and reject duplicate keys."""
        result = {}

        for name, value in pairs:
            if name in result:
                raise ValueError(f"Duplicate key: {name}")
            result[name] = value

        return result

    def declaration(self, name, value):
        """Register a compile-time constant."""
        name = str(name)

        if name in self.constants:
            raise ValueError(f"Duplicate constant: {name}")

        self.constants[name] = value

    def reference(self, name):
        """Retrieve a previously declared constant."""
        name = str(name)

        if name not in self.constants:
            raise ValueError(f"Undefined constant: {name}")

        return self.constants[name]

    def add(self, left, right):
        """Evaluate a prefix addition expression."""
        self.validate_numbers(left, right)
        return left + right

    def maximum(self, *values):
        """Return the largest numeric operand."""
        self.validate_numbers(*values)
        return max(values)

    def validate_numbers(self, *values):
        """Ensure that all operands are integers."""
        if not all(isinstance(value, int) for value in values):
            raise ValueError("Numeric operands are required")

    def start(self, *values):
        """Return the final configuration value."""
        return values[-1]


def evaluate_config(tree):
    """Evaluate a parsed configuration."""
    return ConfigEvaluator().transform(tree)
