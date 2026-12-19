def catalan_number(n):
    if n == 0 or n == 1:
        return 1
    else:
        result = 0
        for i in range(n):
            result += catalan_number(i) * catalan_number(n - i - 1)
        return result

# Check function to verify the correctness of the generated function
def check_catalan_numbers():
    test_cases = [(10, 16796), (9, 4862), (7, 429)]
    for n, expected in test_cases:
        assert catalan_number(n) == expected, f"Failed for n={n}"
    print("All test cases passed!")

# Run the check function
check_catalan_numbers()
