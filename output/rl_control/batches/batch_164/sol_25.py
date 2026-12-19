def difference(n):
    # Sum of cubes of the first n natural numbers
    sum_cubes = sum(i**3 for i in range(1, n+1))
    
    # Sum of the first n natural numbers
    sum_natural = sum(range(1, n+1))
    
    # Difference
    result = sum_cubes - sum_natural
    
    return result

# Test cases
assert difference(3) == 30
assert difference(5) == 210
assert difference(2) == 6
