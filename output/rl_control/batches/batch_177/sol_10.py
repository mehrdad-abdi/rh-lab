def decimal_to_binary(decimal):
    # Convert decimal to binary and return the string representation without leading zeros
    return bin(decimal).replace("0b", "")

# Test cases
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
