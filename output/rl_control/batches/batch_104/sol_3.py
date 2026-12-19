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
    test_cases = [(5, 65), (10, 280), (15, 645)]
    all_passed = True
    for n, expected in test_cases:
        result = is_octagonal(n)
        if result != expected:
            print(f"Test failed for n={n}. Expected {expected}, got {result}")
            all_passed = False
    if all_passed:
        print("All test cases passed!")

# Run the check function
check_octagonal()
