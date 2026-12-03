import re

from matchers import HasAtLeast, HasFewerThan, PlaysIn


_TOKEN_PATTERN = re.compile(r"\s*(>=|<|=|[A-Za-z_][A-Za-z0-9_]*|\d+)")


def _tokenize(query):
    """Split a query into identifiers, numbers, operators, and boolean words."""
    query = query.strip()
    if not query:
        raise ValueError("Query cannot be empty")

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


def parse(query):
    """Parse a query string into a matcher; ``and`` binds more tightly than ``or``."""
    from matchers import And, Or

    tokens = _tokenize(query)
    position = 0

    def parse_and_group():
        nonlocal position
        matchers = []
        matcher, position = _parse_condition(tokens, position)
        matchers.append(matcher)

        while position < len(tokens) and tokens[position] == "and":
            position += 1
            matcher, position = _parse_condition(tokens, position)
            matchers.append(matcher)

        if len(matchers) == 1:
            return matchers[0]
        return And(*matchers)

    alternatives = [parse_and_group()]
    while position < len(tokens) and tokens[position] == "or":
        position += 1
        alternatives.append(parse_and_group())

    if position != len(tokens):
        raise ValueError(f"Unexpected token: {tokens[position]}")

    if len(alternatives) == 1:
        return alternatives[0]
    return Or(*alternatives)
