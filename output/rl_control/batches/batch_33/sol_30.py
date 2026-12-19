def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers and the sum of the first n natural numbers.

    Args:
    n (int): The number of natural numbers to consider.

    Returns:
    int: The calculated difference.
    """
    # Sum of the first n natural numbers
    sum_n = n * (n + 1) // 2
    
    # Sum of cubes of the first n natural numbers
    sum_cubes_n = sum([i ** 3 for i in range(1, n + 1)])
    
    # Calculate the difference
    difference = sum_cubes_n - sum_n
    
    return difference
