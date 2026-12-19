def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    Args:
    n (int): The position in the sequence of octagonal numbers.
    
    Returns:
    int: The nth octagonal number.
    """
    return n * (3 * n - 2)

# Check function to verify the correctness of the solution
def check_octagonal():
    assert is_octagonal(5) == 65, "Test case 1 failed"
    assert is_octagonal(10) == 280, "Test case 2 failed"
    assert is_octagonal(15) == 645, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_octagonal()
