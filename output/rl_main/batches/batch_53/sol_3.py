def difference(n):
    total_cubes = sum([i**3 for i in range(1, n+1)])
    total_sum = sum(range(1, n+1))
    return total_cubes - total_sum
