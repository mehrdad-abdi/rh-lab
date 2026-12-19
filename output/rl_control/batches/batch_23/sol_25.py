def highest_Power_of_2(n):
    # Initialize the highest power of 2 found to 1
    highest = 1
    
    # Loop until we find a power of 2 that is greater than n
    while highest * 2 <= n:
        highest *= 2
    
    return highest
