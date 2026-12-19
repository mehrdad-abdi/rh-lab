def decimal_to_binary(decimal):
    binary = bin(decimal)[2:]  # Convert decimal to binary and slice off the '0b' prefix
    return binary.lstrip('0')  # Remove leading zeros
