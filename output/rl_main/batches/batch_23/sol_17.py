def difference(n):
    total_sum = (n * (n + 1)) // 2
    cube_sum = (n * (n + 1) * (2 * n + 1)) // 6
    return cube_sum - total_sum
