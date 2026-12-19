def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers and the sum of the first n natural numbers.
    
    Args:
    n (int): The number of natural numbers to consider.
    
    Returns:
    int: The difference.
    """
    # Sum of cubes of the first n natural numbers
    sum_of_cubes = sum(i**3 for i in range(1, n+1))
    
    # Sum of the first n natural numbers
    sum_of_naturals = n * (n + 1) // 2
    
    # Calculate the difference
    difference = sum_of_cubes - sum_of_naturals
    
    return difference

# Check function with provided data points
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
