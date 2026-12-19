def difference(n):
    sum_natural = n * (n + 1) // 2
    sum_cubes = n * (n + 1) * (2 * n + 1) // 6
    return sum_cubes - sum_natural
