def difference(n):
    # Sum of cubes of the first n natural numbers
    sum_of_cubes = sum([i**3 for i in range(1, n+1)])
    
    # Sum of the first n natural numbers
    sum_of_naturals = sum(range(1, n+1))
    
    # Difference between the sum of cubes and the sum of natural numbers
    difference = sum_of_cubes - sum_of_naturals
    
    return difference
