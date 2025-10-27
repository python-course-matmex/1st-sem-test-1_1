def fast_pow(number, power):
    result = number
    flag = False
    
    if not isinstance(result,int) or not isinstance(power,int):
        raise ValueError("Please, input only integers numbers")
    
    if power == 0:
        return result
    if power < 1:
        power = abs(power)
        flag = True

    while power != 1:
        result *= result
        power = power // 2
    return result if not flag else 1 / result
