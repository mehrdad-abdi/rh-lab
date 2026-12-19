def highest_Power_of_2(n):
    power = 1
    while power <= n:
        power *= 2
    return power // 2  # Return the highest power of 2 less than or equal to n

# Test cases to verify the correctness of the function
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
