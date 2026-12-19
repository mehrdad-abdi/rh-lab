def next_Perfect_Square(n):
    import math
    root = math.isqrt(n) + 1
    return root * root

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for input_val, expected_output in test_cases:
        assert next_Perfect_Square(input_val) == expected_output, f"Failed for input: {input_val}"
    print("All test cases passed!")

check_function()
