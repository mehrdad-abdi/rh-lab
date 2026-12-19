def highest_Power_of_2(n):
    # If n is already a power of 2, return n
    if (n & (n - 1)) == 0:
        return n
    # Initialize the highest power of 2 found
    highest_power = 1
    # Start from 2 and increment by 2 until it exceeds n
    while highest_power * 2 <= n:
        highest_power *= 2
    return highest_power
