import math

def highest_Power_of_2(n):
    # Find the floor logarithm base 2 of n
    log_value = math.floor(math.log2(n))
    # Return 2 raised to the power of the floor logarithm
    return 2 ** log_value
