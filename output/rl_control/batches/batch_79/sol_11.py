def difference(n):
    cube_sum = sum([i**3 for i in range(1, n+1)])
    number_sum = sum(range(1, n+1))
    return cube_sum - number_sum
