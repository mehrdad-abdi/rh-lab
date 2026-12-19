import math

def highest_Power_of_2(n):
    highest_power = 1
    while highest_power <= n:
        highest_power *= 2
    return highest_power // 2  # Divide by 2 to get the largest power of 2 less than or equal to n
