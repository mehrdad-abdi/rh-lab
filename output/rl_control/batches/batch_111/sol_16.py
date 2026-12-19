def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    
    # Calculate the sum of the first n natural numbers
    sum_of_numbers = n * (n + 1) // 2
    
    # Calculate the difference
    difference = sum_of_cubes - sum_of_numbers
    
    return difference

# Check function with provided data points
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
