def luhn_check(card_number: str) -> bool:
    if not isinstance(card_number, str):
        raise TypeError("Card number value must be of string type")
    if not all([symbol in '0123456789 ' for symbol in card_number]):
        raise ValueError("The argument must be a string of numbers separated by spaces or without them")
    
    digits = [int(d) for d in str(card_number) if d.isdigit()]

    if len(digits) < 2:
        raise ValueError("The argument must be a string of numbers (more than 1) separated by spaces or without them")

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


def util() -> None:
    while True:
        try:
            user_input = input("Enter the card number: \n")
            if user_input == "-1":
                return
            result = luhn_check(user_input)
            if result:
                print("Correct!")
            else:
                print("Incorrect")
        except ValueError:
            print("The card number must be a string of numbers (more than 1) separated by spaces or without them")
        except KeyboardInterrupt:
            print("To exit, please enter -1")


util()
