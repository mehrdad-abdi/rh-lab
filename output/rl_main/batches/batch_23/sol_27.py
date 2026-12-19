import math

def highest_Power_of_2(n):
    # Find the floor of the logarithm base 2 of n
    # This gives the highest power of 2 less than or equal to n
    power = math.floor(math.log2(n))
    return 2 ** power
