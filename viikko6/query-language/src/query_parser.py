import re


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
