def difference(n):
    # Sum of the first n natural numbers
    sum_n = n * (n + 1) // 2
    
    # Sum of the cubes of the first n natural numbers
    sum_cubes_n = (n * (n + 1) * (2 * n + 1)) // 6
    
    # Difference
    difference = sum_cubes_n - sum_n
    
    return difference
