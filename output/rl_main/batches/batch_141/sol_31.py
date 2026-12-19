import math

def highest_Power_of_2(n):
    highest_power = 0
    while (1 << highest_power) <= n:
        highest_power += 1
    return 1 << (highest_power - 1)
