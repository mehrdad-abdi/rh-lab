def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_cubes = (n * (n + 1) // 2) ** 2
    # Calculate the sum of the first n natural numbers
    sum_numbers = n * (n + 1) // 2
    # Calculate the difference
    result = sum_cubes - sum_numbers
    return result
