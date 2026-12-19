def decimal_to_binary(n):
    if n == 0:
        return '0'
    binary_digits = []
    while n > 0:
        binary_digits.append(str(n % 2))
        n = n // 2
    binary_digits.reverse()
    return ''.join(binary_digits)
