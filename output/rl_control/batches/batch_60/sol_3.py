def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers
    and the sum of the first n natural numbers.

    :param n: int - the number of initial natural numbers
    :return: int - the difference
    """
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    sum_of_numbers = n * (n + 1) // 2
    return sum_of_cubes - sum_of_numbers

# Check function with provided data points
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
