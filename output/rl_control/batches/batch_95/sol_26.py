def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_cubes = sum(i**3 for i in range(1, n+1))
    
    # Calculate the sum of the first n natural numbers
    sum_natural = sum(range(1, n+1))
    
    # Calculate the difference between the two sums
    difference = sum_cubes - sum_natural
    
    return difference

# Test cases
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
