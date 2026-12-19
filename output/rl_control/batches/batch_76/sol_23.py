def catalan_number(n):
    # Base cases
    if n <= 1:
        return 1
    # Recursive case
    return (4 * n - 2) * catalan_number(n - 1) // (n + 1)

# Check function with provided data points
def check_catalan():
    test_cases = [(10, 16796), (9, 4862), (7, 429)]
    for n, expected in test_cases:
        result = catalan_number(n)
        assert result == expected, f"Test failed for n={n}. Expected {expected}, got {result}."
    print("All tests passed!")

# Run the check function
check_catalan()
