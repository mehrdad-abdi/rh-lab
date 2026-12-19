def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Args:
    n (int): The position in the sequence of octagonal numbers.
    
    Returns:
    int: The nth octagonal number.
    """
    return 3 * n**2 - 2

# Check function to verify the correctness of the solution
def check_octagonal():
    test_cases = [(5, 65), (10, 280), (15, 645)]
    for n, expected in test_cases:
        assert is_octagonal(n) == expected, f"Failed for n={n}"
    print("All test cases passed!")

# Run the check function
check_octagonal()
