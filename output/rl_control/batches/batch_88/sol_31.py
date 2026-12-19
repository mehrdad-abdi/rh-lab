def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_cubes = sum([i**3 for i in range(1, n+1)])
    
    # Calculate the sum of the first n natural numbers
    sum_naturals = sum(range(1, n+1))
    
    # Calculate the difference
    result = sum_cubes - sum_naturals
    
    return result
