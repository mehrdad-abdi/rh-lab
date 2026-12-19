def highest_Power_of_2(n):
    # Iterate from 31 down to 1 to find the highest power of 2 less than or equal to n
    for i in range(31, 0, -1):
        # If the current power of 2 is less than or equal to n, return it
        if 2 ** i <= n:
            return 2 ** i
