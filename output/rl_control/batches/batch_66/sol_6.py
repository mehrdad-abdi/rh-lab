import math

def highest_Power_of_2(n):
    # Calculate the highest power of 2 less than or equal to n
    return 2 ** math.floor(math.log2(n))

# Test cases to verify the correctness of the function
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
