def highest_Power_of_2(n):
    # Iterate from 32 down to 1 to find the highest power of 2 less than or equal to n
    for i in range(32, 0, -1):
        # If the current number is less than or equal to n, return it
        if n >= i:
            return i
