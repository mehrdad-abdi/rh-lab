def decimal_to_binary(decimal):
    # Convert the decimal number to binary
    binary_str = bin(decimal).replace("0b", "")
    return binary_str

# Check function to verify the correctness of the solution
def check_function():
    assert decimal_to_binary(8) == '1000'
    assert decimal_to_binary(18) == '10010'
    assert decimal_to_binary(7) == '111'
    print("All test cases passed!")

# Run the check function
check_function()
