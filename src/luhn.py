def luhn_check(card_number: str) -> bool:
    if not isinstance(card_number, str):
        raise TypeError("Card number value must be of string type")
    if not all([symbol in '0123456789 ' for symbol in card_number]):
        raise ValueError("The argument must be a string of numbers separated by spaces")
    
    digits = [int(d) for d in str(card_number) if d.isdigit()]
    control = digits.pop()
    digits_reversed = digits[::-1]
    total = 0
    for i in range(len(digits_reversed)):
        if i % 2 == 0:
            doubled = digits_reversed[i] * 2
            if doubled > 9:
                doubled -= 9
            total += doubled
        else:
            total += digits_reversed[i]
    
    return (total + control) % 10 == 0
