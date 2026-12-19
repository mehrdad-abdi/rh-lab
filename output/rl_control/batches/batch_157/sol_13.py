def decimal_to_binary(decimal):
    # Convert the decimal number to its binary representation
    binary_representation = bin(decimal).replace("0b", "")
    return binary_representation

# Test cases to verify the correctness of the function
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
