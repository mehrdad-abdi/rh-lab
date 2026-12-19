def difference(n):
    # Sum of cubes of the first n natural numbers
    sum_cubes = (n * (n + 1) // 2) ** 2
    # Sum of the first n natural numbers
    sum_natural_numbers = n * (n + 1) // 2
    # Difference
    return sum_cubes - sum_natural_numbers

# Test cases
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
