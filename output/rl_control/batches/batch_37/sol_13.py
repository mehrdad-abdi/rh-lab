def decimal_to_binary(n):
    """Convert a decimal number to its binary equivalent as a string."""
    if n == 0:
        return '0'
    binary_str = ''
    while n > 0:
        binary_str = str(n % 2) + binary_str
        n //= 2
    return binary_str
