def difference(n):
    sum_cubes = 0
    sum_natural = 0
    
    for i in range(1, n+1):
        sum_cubes += i**3
        sum_natural += i
    
    return sum_cubes - sum_natural
