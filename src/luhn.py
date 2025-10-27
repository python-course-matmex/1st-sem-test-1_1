def luhn_check(cardNumber):
    digits = [int(d) for d in str(cardNumber) if d.isdigit()]
     
    if len(digits) == 0 or \
    any(ch not in "0123456789 " for ch in str(cardNumber)):
        raise ValueError("Please, only input integers")

    control = digits.pop()
    parity = (len(digits)) % 2
    total = 0
    for i in range(len(digits)):
        if i % 2 != parity:
            doubled = digits[i] * 2
            if doubled > 9:
                doubled -= 9
            total += doubled
        else:
            total += digits[i]

    return (total + control) % 10 == 0

if __name__ == "__main__":
    while True:
        inpt = input("Enter number of your card:")
        if inpt == "-1":
            print("Goodbye!")
            break
        try:
            res = luhn_check(inpt)
            print("correct" if res else "incorrect")
        except:
            print("Please,try again,\nEnter only integer positive numbers")

