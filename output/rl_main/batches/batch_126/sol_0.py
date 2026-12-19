def decimal_to_binary(decimal_number):
    if decimal_number == 0:
        return '0'
    binary_string = ''
    while decimal_number > 0:
        binary_string = str(decimal_number % 2) + binary_string
        decimal_number = decimal_number // 2
    return binary_string
