def highest_Power_of_2(n):
    result = 1
    while result * 2 <= n:
        result *= 2
    return result
