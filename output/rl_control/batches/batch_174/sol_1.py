def highest_Power_of_2(n):
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(10, 8), (19, 16), (32, 32)]
    for n, expected in test_cases:
        result = highest_Power_of_2(n)
        assert result == expected, f"Failed for {n}: expected {expected}, got {result}"
    print("All test cases passed!")

check_function()
