import math

def highest_Power_of_2(n):
    # Calculate the logarithm base 2 of n
    log2_n = math.log2(n)
    # Round down to the nearest whole number
    highest_power = math.floor(log2_n)
    # Calculate 2 raised to the power of the highest power found
    result = 2 ** highest_power
    return result
