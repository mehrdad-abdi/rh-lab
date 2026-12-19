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
def check_octagonal():
    assert is_octagonal(5) == 65
    assert is_octagonal(10) == 280
    assert is_octagonal(15) == 645
    print("All tests passed!")

# Run the check function
check_octagonal()
