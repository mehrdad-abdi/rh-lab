def sum(a, b):
    # Initialize sum to 0
    common_sum = 0
    
    # Iterate through all numbers from 1 to the minimum of a and b
    for i in range(1, min(a, b) + 1):
        # Check if i is a divisor of both a and b
        if a % i == 0 and b % i == 0:
            # Add i to the common_sum
            common_sum += i
    
    # Return the sum of common divisors
    return common_sum
