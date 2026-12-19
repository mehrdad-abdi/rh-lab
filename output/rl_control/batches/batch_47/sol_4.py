def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_cubes = (n * (n + 1) // 2) ** 2
    
    # Calculate the sum of the first n natural numbers
    sum_natural = n * (n + 1) // 2
    
    # Calculate the difference between the sum of cubes and the sum of natural numbers
    result = sum_cubes - sum_natural
    return result
