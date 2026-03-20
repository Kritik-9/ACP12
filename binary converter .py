def decimal_to_binary():
    n = int(input("What number would you like to convert?"))
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        rem = n % 2
        binary = str(rem) + binary
        n = n // 2
    return binary
print(decimal_to_binary())