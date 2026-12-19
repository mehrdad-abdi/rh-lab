def is_octagonal(n):
    # The formula to calculate the nth octagonal number is: 3n^2 - 2n
    return 3 * n * n - 2 * n

# Check function to verify the correctness of the solution
def check_octagonal():
    test_cases = [(5, 65), (10, 280), (15, 645)]
    for n, expected in test_cases:
        result = is_octagonal(n)
        assert result == expected, f"Failed for n={n}: expected {expected}, got {result}"
    print("All test cases passed successfully.")

# Run the check function to verify the solution
check_octagonal()
