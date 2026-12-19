def decimal_to_binary(n):
    binary_representation = ''
    while n > 0:
        remainder = n % 2
        binary_representation = str(remainder) + binary_representation
        n = n // 2
    return binary_representation
