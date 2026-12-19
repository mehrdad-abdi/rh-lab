def decimal_to_binary(decimal_number):
    if decimal_number == 0:
        return '0'
    binary_representation = ''
    while decimal_number > 0:
        remainder = decimal_number % 2
        binary_representation = str(remainder) + binary_representation
        decimal_number //= 2
    return binary_representation
