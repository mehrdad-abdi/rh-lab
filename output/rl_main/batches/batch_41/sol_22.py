import math

def highest_Power_of_2(n):
    # Calculate the highest power of 2 less than or equal to n
    highest_power = 2 ** math.floor(math.log2(n))
    return highest_power
