def decimal_to_binary(n):
    """
    Convert a decimal number to its binary equivalent as a string.

    :param n: Decimal number to be converted.
    :return: Binary equivalent as a string without leading zeros.
    """
    if n == 0:
        return '0'
    binary_digits = []
    while n > 0:
        binary_digits.append(str(n % 2))
        n //= 2
    # Join the list of binary digits to form the final string
    return ''.join(binary_digits[::-1])
