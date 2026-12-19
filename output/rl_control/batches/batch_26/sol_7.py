def decimal_to_binary(decimal):
    # Base case: if the decimal is 0, return '0'
    if decimal == 0:
        return '0'
    # Convert the decimal to binary using the built-in bin function
    binary = bin(decimal)[2:]  # Remove the '0b' prefix from the binary string
    # Return the binary string
    return binary
