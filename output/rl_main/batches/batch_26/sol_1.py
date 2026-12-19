def decimal_to_binary(decimal_number):
    binary_string = ""
    while decimal_number > 0:
        remainder = decimal_number % 2
        binary_string = str(remainder) + binary_string
        decimal_number = decimal_number // 2
    return binary_string if binary_string else '0'
