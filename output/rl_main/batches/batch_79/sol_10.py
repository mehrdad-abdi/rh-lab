def difference(n):
    sum_of_cubes = sum(x**3 for x in range(1, n+1))
    sum_of_n = sum(range(1, n+1))
    return sum_of_cubes - sum_of_n
