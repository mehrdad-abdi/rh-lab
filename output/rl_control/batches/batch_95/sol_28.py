def difference(n):
    # Sum of cubes of the first n natural numbers
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    
    # Sum of the first n natural numbers
    sum_of_natural_numbers = n * (n + 1) // 2
    
    # Difference between the two sums
    return sum_of_cubes - sum_of_natural_numbers

# Test cases
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
