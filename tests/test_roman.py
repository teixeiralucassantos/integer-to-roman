import pytest

from integer_to_roman import RomanConversionError, int_to_roman


def _roman_to_int(roman):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    previous = 0
    for char in reversed(roman):
        value = values[char]
        if value < previous:
            total -= value
        else:
            total += value
            previous = value
    return total


class TestIntToRoman:
    def test_a_simple_number(self):
        assert int_to_roman(3) == "III"

    def test_a_mixed_number(self):
        assert int_to_roman(58) == "LVIII"

    def test_a_number_using_multiple_subtractive_pairs(self):
        assert int_to_roman(1994) == "MCMXCIV"

    def test_the_four_standard_subtractive_pairs(self):
        assert int_to_roman(4) == "IV"
        assert int_to_roman(9) == "IX"
        assert int_to_roman(40) == "XL"
        assert int_to_roman(90) == "XC"

    def test_the_smallest_and_largest_valid_values(self):
        assert int_to_roman(1) == "I"
        assert int_to_roman(3999) == "MMMCMXCIX"


class TestValidation:
    def test_zero_is_rejected(self):
        with pytest.raises(RomanConversionError):
            int_to_roman(0)

    def test_a_value_above_3999_is_rejected(self):
        with pytest.raises(RomanConversionError):
            int_to_roman(4000)


class TestExhaustiveRoundTripAgainstAnIndependentReference:
    def test_every_integer_from_1_to_3999_round_trips_correctly(self):
        """The core correctness property: converting every valid
        integer to Roman numerals and back, using an independent
        roman-to-int reference implementation, must reproduce the
        original integer exactly - confirming the greedy symbol-
        subtraction table produces a correctly decodable numeral
        for every value in the supported range, not just a few
        hand-picked examples."""
        for n in range(1, 4000):
            roman = int_to_roman(n)
            assert _roman_to_int(roman) == n
