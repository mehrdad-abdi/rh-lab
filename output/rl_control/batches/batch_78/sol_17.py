def sum(x, y):
    # Initialize the sum of common divisors to 0
    common_divisor_sum = 0
    
    # Iterate through all numbers from 1 to the minimum of x and y
    for i in range(1, min(x, y) + 1):
        # If i is a divisor of both x and y, add it to the sum
        if x % i == 0 and y % i == 0:
            common_divisor_sum += i
            
    # Return the total sum of common divisors
    return common_divisor_sum
