def decimal_to_binary(decimal):
    return bin(decimal).replace("0b", "")

# Check function to verify the correctness of the solution
def check_conversion():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    for decimal, expected in test_cases:
        result = decimal_to_binary(decimal)
        assert result == expected, f"Expected {expected}, got {result} for decimal {decimal}"
    print("All test cases passed successfully.")

check_conversion()
