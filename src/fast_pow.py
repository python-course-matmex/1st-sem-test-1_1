def fast_pow(number: int, power: int) -> int:
    if not isinstance(number, int) or not isinstance(power, int):
        raise TypeError("Arguments must be of integer type")
    if power < 0:
        raise ValueError("The power must be a positive number")
    
    if power == 0:
        return 1
    
    result = 1
    base = number
    while power > 0:
        if power % 2 == 1:
            result *= base
        base *= base
        power //= 2

    return result
