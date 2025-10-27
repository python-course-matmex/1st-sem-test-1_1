from src.luhn import luhn_check


def test_good():
    assert luhn_check("4532 0151 1283 0366")


def test_bad():
    assert not luhn_check("4561 2612 1234 5463")


def test_incorrect_data():
    luhn_check("adghjdfg asdggf ad ff 1")
    assert False


def test_not_enough_numbers():
    luhn_check("1")
    assert False


def test_empty_value():
    luhn_check("")
    assert False
