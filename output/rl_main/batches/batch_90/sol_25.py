import math

def highest_Power_of_2(n):
    # Initialize the result to 1 (the smallest power of 2)
    result = 1
    # Loop until the result is greater than n
    while result <= n:
        # Double the result to find the next power of 2
        result *= 2
    # Return the result minus 1 to get the highest power of 2 less than or equal to n
    return result - 1
