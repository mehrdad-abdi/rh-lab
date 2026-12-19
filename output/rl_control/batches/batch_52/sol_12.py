def decimal_to_binary(decimal):
    # Use the built-in bin function to convert decimal to binary
    binary_str = bin(decimal).replace("0b", "")  # Remove the '0b' prefix
    return binary_str
