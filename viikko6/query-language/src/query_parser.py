import re

from matchers import HasAtLeast, HasFewerThan, PlaysIn


_TOKEN_PATTERN = re.compile(r"\s*(>=|<|=|[A-Za-z_][A-Za-z0-9_]*|\d+)")


def _tokenize(query):
    """Split a query into identifiers, numbers, operators, and boolean words."""
    tokens = []
    position = 0

    while position < len(query):
        match = _TOKEN_PATTERN.match(query, position)
        if match is None:
            raise ValueError(f"Unexpected character at position {position}")

        tokens.append(match.group(1))
        position = match.end()

    return tokens


def _parse_condition(tokens, position):
    """Parse one field comparison and return its matcher and next position."""
    if position + 2 >= len(tokens):
        raise ValueError("A condition must contain a field, operator, and value")

    field, operator, value = tokens[position:position + 3]

    if field == "team" and operator == "=":
        matcher = PlaysIn(value)
    elif field in {"goals", "assists", "points"} and operator in {">=", "<"}:
        try:
            numeric_value = int(value)
        except ValueError as error:
            raise ValueError(f"Expected an integer value for {field}") from error

        if operator == ">=":
            matcher = HasAtLeast(numeric_value, field)
        else:
            matcher = HasFewerThan(numeric_value, field)
    else:
        raise ValueError(f"Unsupported condition: {field} {operator} {value}")

    return matcher, position + 3
