def difference(n):
    sum_cubes = sum(i**3 for i in range(1, n + 1))
    sum_natural_numbers = sum(range(1, n + 1))
    return sum_cubes - sum_natural_numbers
