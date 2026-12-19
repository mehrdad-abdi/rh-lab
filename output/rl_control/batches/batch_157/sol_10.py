def decimal_to_binary(decimal):
    return bin(decimal).replace("0b", "")

# Check function with provided data points
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
