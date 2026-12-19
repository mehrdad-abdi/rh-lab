import math

def highest_Power_of_2(n):
    if n == 0:
        return 0
    else:
        power = 0
        while 2 ** power <= n:
            power += 1
        return 2 ** (power - 1)
