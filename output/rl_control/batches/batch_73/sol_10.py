def decimal_to_binary(decimal):
    # Use the built-in bin function to convert the decimal to binary
    binary = bin(decimal)
    # Strip the '0b' prefix added by the bin function
    binary = binary[2:]
    return binary

# Test cases to verify the correctness of the function
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
