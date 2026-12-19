def difference(n):
    sum_cubes = sum(x**3 for x in range(1, n + 1))
    sum_natural = sum(range(1, n + 1))
    return sum_cubes - sum_natural

# Check function with provided data points
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
