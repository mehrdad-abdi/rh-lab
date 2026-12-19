def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    An octagonal number is a figurate number that represents an octagon with dots. 
    The nth octagonal number is given by the formula: n * (3n - 2).
    
    Parameters:
    n (int): The position in the sequence of octagonal numbers.
    
    Returns:
    int: The nth octagonal number.
    """
    return n * (3 * n - 2)

# Check function to verify the correctness of the solution
def check_octagonal():
    test_cases = [(5, 65), (10, 280), (15, 645)]
    for n, expected in test_cases:
        result = is_octagonal(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

# Run the check function
check_octagonal()
