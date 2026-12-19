def decimal_to_binary(n):
    if n == 0:
        return '0'
    binary_digits = []
    while n:
        binary_digits.append(str(n % 2))
        n = n // 2
    # Reverse the list to get the correct binary representation
    binary_digits.reverse()
    # Join the digits to form the final binary string
    return ''.join(binary_digits)
