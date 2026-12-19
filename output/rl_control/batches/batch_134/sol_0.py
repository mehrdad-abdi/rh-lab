def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    # Calculate the sum of the first n natural numbers
    sum_of_naturals = n * (n + 1) // 2
    # Return the difference
    return sum_of_cubes - sum_of_naturals

# Test cases
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
