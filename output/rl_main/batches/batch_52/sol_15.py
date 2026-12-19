def decimal_to_binary(n):
    binary_str = ''
    while n > 0:
        remainder = n % 2
        binary_str = str(remainder) + binary_str
        n = n // 2
    return binary_str if binary_str else '0'
