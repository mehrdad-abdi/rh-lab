def decimal_to_binary(n):
    """
    Convert a given decimal number to its binary equivalent as a string with no leading zeros.

    Args:
    n (int): The decimal number to be converted.

    Returns:
    str: The binary equivalent of the given decimal number as a string.
    """
    if n == 0:
        return "0"
    binary_digits = []
    while n > 0:
        binary_digits.append(str(n % 2))
        n //= 2
    binary_digits.reverse()
    return ''.join(binary_digits)
