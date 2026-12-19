def decimal_to_binary(n):
    # Convert the decimal number to binary and remove '0b' prefix
    binary_str = bin(n)[2:]
    # Remove leading zeros by slicing from the first non-zero character
    binary_str = binary_str.lstrip('0')
    return binary_str
