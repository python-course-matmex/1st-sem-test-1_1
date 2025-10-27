def fast_pow(number: int, power: int) -> int | None:
    if type(number) != int or type(power) != int:
        raise Exception("Arguments must be of integer type")
    result = number
    while power != 1:
        result *= result
        power = power // 2
    return result
