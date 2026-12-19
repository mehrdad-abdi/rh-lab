def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers and the sum of the first n natural numbers.

    Args:
    n (int): The number of initial natural numbers to consider.

    Returns:
    int: The difference.
    """
    sum_of_cubes = sum(x**3 for x in range(1, n+1))
    sum_of_naturals = sum(range(1, n+1))
    return sum_of_cubes - sum_of_naturals
