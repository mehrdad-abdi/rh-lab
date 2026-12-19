def sum(a, b):
    # Initialize sum
    total_sum = 0
    
    # Loop through all numbers from 1 to the minimum of the two numbers
    for i in range(1, min(a, b) + 1):
        # If i is a divisor of both a and b, add it to the total sum
        if a % i == 0 and b % i == 0:
            total_sum += i
            
    return total_sum
