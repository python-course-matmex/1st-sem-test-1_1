from src.fast_pow import fast_pow
import pytest


def test_two_power_two():
    assert fast_pow(2, 2) == 4


def test_negative():
    assert fast_pow(-1, 4) == 1


def test_zero():
    assert fast_pow(123, 0) == 123


def test_false():
    with pytest.raises(ValueError):
        fast_pow("a", -1.232)
