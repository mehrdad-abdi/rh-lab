def highest_Power_of_2(n):
    # Initialize the result to 0
    result = 0
    
    # Loop until the current result is greater than n
    while 2 ** result <= n:
        result += 1
    
    # The result is the highest power of 2 less than or equal to n
    return result - 1
