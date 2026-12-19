def difference(n):
    sum_n = (n * (n + 1)) // 2  # Sum of first n natural numbers
    sum_cubes = (n * (n + 1) * (2 * n + 1)) // 6  # Sum of cubes of first n natural numbers
    return sum_cubes - sum_n
