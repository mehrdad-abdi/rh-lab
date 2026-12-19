def difference(n):
    # Calculate the sum of the cubes of the first n natural numbers
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    
    # Calculate the sum of the first n natural numbers
    sum_of_natural_numbers = n * (n + 1) // 2
    
    # Calculate the difference
    difference = sum_of_cubes - sum_of_natural_numbers
    
    return difference
