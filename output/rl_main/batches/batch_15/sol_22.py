import math

def highest_Power_of_2(n):
    power = math.floor(math.log2(n))
    return 2 ** power
