def sum(x, y):
    # Initialize sum of common divisors to 0
    total_sum = 0
    
    # Iterate through all numbers from 1 to the minimum of x and y
    for i in range(1, min(x, y) + 1):
        # Check if i is a divisor of both x and y
        if x % i == 0 and y % i == 0:
            total_sum += i
    
    # Return the total sum of common divisors
    return total_sum
