def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers and the sum of the first n natural numbers.

    Args:
    n (int): The number of natural numbers to consider.

    Returns:
    int: The difference.
    """
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    sum_of_natural_numbers = n * (n + 1) // 2
    return sum_of_cubes - sum_of_natural_numbers
