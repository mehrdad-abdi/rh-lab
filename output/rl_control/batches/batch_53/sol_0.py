def difference(n):
    sum_cubes = (n * (n + 1) // 2) ** 2
    sum_naturals = n * (n + 1) // 2
    return sum_cubes - sum_naturals
