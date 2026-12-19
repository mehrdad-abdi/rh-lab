def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers
    and the sum of the first n natural numbers.
    
    :param n: The number of natural numbers to consider.
    :return: The difference between the sum of cubes and the sum of the first n natural numbers.
    """
    sum_of_cubes = sum(i**3 for i in range(1, n+1))
    sum_of_natural_numbers = sum(range(1, n+1))
    return sum_of_cubes - sum_of_natural_numbers

# Test cases
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
