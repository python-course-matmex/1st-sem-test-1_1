def fastPow(number, power):
    result = number
    flag = False
    
    if power == 0:
        return result
    if power < 1:
        power = abs(power)
        flag = True

    while power != 1:
        result *= result
        power = power // 2
    return result if not flag else 1 / result
