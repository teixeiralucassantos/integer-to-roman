# integer-to-roman

Converting an integer to its Roman numeral representation, built
entirely from scratch via greedy symbol subtraction.

## Decisions worth knowing

- **The subtractive pairs (4, 9, 40, 90, 400, 900) are listed as
  ordinary entries in the value-descending symbol table**, right
  alongside the basic symbols - `"CM"` for 900, `"IV"` for 4, and
  so on - rather than being detected with separate logic for "when
  does a smaller numeral precede a larger one." Treating them as
  first-class symbols is what reduces the whole algorithm to a
  single greedy loop.
- **The greedy loop repeatedly subtracts the largest symbol value
  that still fits** (via `divmod`, handling repeated symbols like
  `"III"` or `"MMM"` in one step rather than one subtraction at a
  time) and appends its symbol, until nothing remains - greedy
  works correctly here because of a special property of this
  particular symbol set (every symbol's value is at least double
  the next smaller one, roughly), which isn't true of greedy
  algorithms in general but is true for standard Roman numerals.
- **Only the conventional range 1 to 3999 is supported** - the
  standard symbol set has no way to represent 4000 or more without
  extra notation (such as a bar over a numeral to multiply it by
  1000), which this implementation does not attempt to support.

## Usage

```python
from integer_to_roman import int_to_roman

int_to_roman(1994)  # "MCMXCIV"
int_to_roman(58)    # "LVIII"
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a copyright-year and
book-chapter formatting scenario, the four standard subtractive
pairs, the smallest and largest valid values, validation, and an
exhaustive round-trip check (via an independent roman-to-int
reference) across every integer from 1 to 3999.

- `test_every_integer_from_1_to_3999_round_trips_correctly` is the
  strongest available correctness check - confirming the greedy
  symbol table produces a correctly decodable numeral for every
  value in the supported range, not just the classic hand-picked
  examples.

## Known limitations

- Restricted to the range 1-3999, the conventional limit of
  standard Roman numeral notation without extended symbols; values
  outside this range are rejected with `RomanConversionError`
  rather than silently producing an incorrect or non-standard
  result.
- Only converts integer to Roman; the reverse direction
  (Roman-to-integer) is implemented only inside this project's own
  test suite as a verification reference, not exposed as part of
  the public API.
