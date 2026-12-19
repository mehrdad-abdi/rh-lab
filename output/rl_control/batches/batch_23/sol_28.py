def highest_Power_of_2(n):
    if n == 1:
        return 1
    power = 0
    while True:
        power = 2 ** power
        if power > n:
            return 2 ** (power - 1)
