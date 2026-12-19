def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Args:
    n (int): The position in the sequence of octagonal numbers.
    
    Returns:
    int: The nth octagonal number.
    """
    return 3 * n * n - 2 * n

# Check function to verify the correctness of the solution
def check_octagonal_numbers():
    test_cases = [(5, 65), (10, 280), (15, 645)]
    for n, expected in test_cases:
        result = is_octagonal(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

check_octagonal_numbers()
