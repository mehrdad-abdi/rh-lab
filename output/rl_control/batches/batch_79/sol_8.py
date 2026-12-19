def difference(n):
    sum_of_squares = (n * (n + 1) * (2 * n + 1)) // 6
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    return sum_of_cubes - sum_of_squares
