def difference(n):
    sum_cubes = sum(x**3 for x in range(1, n+1))
    sum_natural = sum(range(1, n+1))
    return sum_cubes - sum_natural
