from math import factorial

def catalan_number(n):
    """
    Calculate the nth Catalan number.
    
    Args:
    n (int): The position in the Catalan sequence.
    
    Returns:
    int: The nth Catalan number.
    """
    if n == 0:
        return 1
    else:
        return (4 * (2 * n + 1) * catalan_number(n - 1)) // (n + 1)

# Check function to verify the correctness of the solution
def check_catalan():
    test_cases = [(10, 16796), (9, 4862), (7, 429)]
    for n, expected in test_cases:
        result = catalan_number(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed.")

# Run the check function
check_catalan()
