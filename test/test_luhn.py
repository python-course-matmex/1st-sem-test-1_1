import pytest
from src.luhn import luhnCheck


def test_good():
    assert luhnCheck("3571 2612 1234 5467")


def test_bad():
    assert not luhnCheck("4561 2612 1234 5463")


def test_incorrect():
  with pytest.raises(ValueError):
        luhnCheck("aaaaa")
