def decimal_to_binary(decimal):
    # Convert the decimal number to binary and return it as a string without leading zeros
    return bin(decimal).replace("0b", "")
