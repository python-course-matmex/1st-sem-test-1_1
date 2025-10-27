def fast_pow(number: int, power: int) -> int:
    if type(number) != int or type(power) != int:
        raise Exception("Arguments must be of integer type")
    if power < 0:
        raise Exception("The power must be a positive number")
    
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
