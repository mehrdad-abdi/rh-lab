def decimal_to_binary(decimal_number):
    if decimal_number == 0:
        return "0"
    binary_result = ""
    while decimal_number > 0:
        remainder = decimal_number % 2
        binary_result = str(remainder) + binary_result
        decimal_number = decimal_number // 2
    return binary_result
