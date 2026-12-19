def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers
    and the sum of the first n natural numbers.

    Args:
    n (int): The number of initial natural numbers to consider.

    Returns:
    int: The difference.
    """
    sum_of_cubes = sum([i**3 for i in range(1, n+1)])
    sum_of_natural_numbers = sum(range(1, n+1))
    return sum_of_cubes - sum_of_natural_numbers

# Check function to verify the correctness of the solution
def check_function():
    assert difference(3) == 30, "Test case 1 failed"
    assert difference(5) == 210, "Test case 2 failed"
    assert difference(2) == 6, "Test case 3 failed"
    print("All test cases passed!")

check_function()
