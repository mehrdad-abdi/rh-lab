def highest_Power_of_2(n):
    if n == 0:
        return 1
    power = 1
    while power * 2 <= n:
        power *= 2
    return power
