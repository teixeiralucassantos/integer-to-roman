"""Converting an integer to its Roman numeral representation, built
from scratch via greedy symbol subtraction: including the
subtractive-pair values (4, 9, 40, 90, 400, 900) as if they were
ordinary symbols in a value-descending table is what makes a
single greedy pass sufficient, with no separate special-casing
logic needed for "when does a smaller numeral precede a larger
one"."""

from __future__ import annotations

__all__ = ["int_to_roman", "RomanConversionError"]

_VALUE_SYMBOLS: list[tuple[int, str]] = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
]


class RomanConversionError(ValueError):
    pass


def int_to_roman(number: int) -> str:
    """Returns the Roman numeral representation of `number`, which
    must be in the range 1 to 3999 (the conventional range for
    standard Roman numerals without extra notation for larger
    values).

    `_VALUE_SYMBOLS` lists every symbol *and* every standard
    subtractive pair (`"CM"` for 900, `"IV"` for 4, and so on) as
    ordinary entries in one value-descending table - treating the
    subtractive pairs as first-class symbols, rather than writing
    separate logic to detect "when a 4 or 9 appears in a given
    place value," is what reduces the entire algorithm to a single
    greedy loop: repeatedly subtract the largest symbol value that
    still fits and append its symbol, until nothing remains.
    """
    if not 1 <= number <= 3999:
        raise RomanConversionError("number must be between 1 and 3999")

    pieces = []
    remaining = number
    for value, symbol in _VALUE_SYMBOLS:
        if remaining == 0:
            break
        count, remaining = divmod(remaining, value)
        pieces.append(symbol * count)

    return "".join(pieces)
