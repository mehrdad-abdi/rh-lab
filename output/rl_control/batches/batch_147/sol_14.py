def decimal_to_binary(decimal):
    # Convert the decimal number to binary and return the string
    binary_str = bin(decimal).replace("0b", "")
    return binary_str

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    for decimal, expected in test_cases:
        result = decimal_to_binary(decimal)
        assert result == expected, f"Failed for {decimal}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
