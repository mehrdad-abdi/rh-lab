def difference(n):
    sum_cubes = sum(x**3 for x in range(1, n+1))
    sum_natural = n * (n + 1) * (2 * n + 1) // 6
    return sum_natural - sum_cubes
