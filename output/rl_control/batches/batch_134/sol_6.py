def difference(n):
    sum_cubes = (n * (n + 1) // 2) ** 2
    sum_natural = n * (n + 1) // 2
    return sum_cubes - sum_natural

# Test cases
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
