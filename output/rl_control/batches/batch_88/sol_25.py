def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers and the sum of the first n natural numbers.
    
    Args:
    n (int): The number of natural numbers to consider.
    
    Returns:
    int: The difference between the two sums.
    """
    sum_cubes = sum(i**3 for i in range(1, n+1))
    sum_natural = sum(range(1, n+1))
    return sum_cubes - sum_natural

# Check function to verify the correctness of the solution
def check_solution():
    assert difference(3) == 30
    assert difference(5) == 210
    assert difference(2) == 6
    print("All tests passed!")

# Run the check function
check_solution()
