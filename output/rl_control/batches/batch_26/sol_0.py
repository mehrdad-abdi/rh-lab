def decimal_to_binary(decimal):
    # Convert the decimal number to binary using the bin() function
    binary_str = bin(decimal)[2:]  # The [2:] slice removes the '0b' prefix from the binary string
    return binary_str
