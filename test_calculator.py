from decimal import Decimal

import pytest

from calculator import Calculator


@pytest.mark.parametrize(
    "a,b,expected",
    [
        ("2", "3", "5"),
        ("-2", "-3", "-5"),
        ("-2", "3", "1"),
        ("0", "0", "0"),
        ("1.25", "2.75", "4"),
        ("0.1", "0.2", "0.3"),
    ],
)
def test_add(a, b, expected):
    result = Calculator.add(Decimal(a), Decimal(b))
    assert result == Decimal(expected)


@pytest.mark.parametrize(
    "a,b,expected",
    [
        ("6", "3", "2"),
        ("-6", "3", "-2"),
        ("0", "5", "0"),
        ("7.5", "2.5", "3"),
        ("-8", "-2", "4"),
    ],
)
def test_divide(a, b, expected):
    result = Calculator.divide(Decimal(a), Decimal(b))
    assert result == Decimal(expected)


@pytest.mark.parametrize("numerator", [1, 0, -1])
def test_divide_by_zero(numerator):
    with pytest.raises(ZeroDivisionError):
        Calculator.divide(numerator, 0)


@pytest.mark.parametrize(
    "number,expected",
    [
        (-7, False), (0, False), (1, False),
        (2, True), (3, True), (4, False),
        (49, False), (97, True),
        (2147483646, False), (2147483647, True),
    ],
)
def test_is_prime_number(number, expected):
    assert Calculator.is_prime_number(number) is expected
