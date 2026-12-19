def sum(n1, n2):
    # Initialize sum of divisors to 0
    sum_divisors = 0
    
    # Loop through all numbers from 1 to the minimum of n1 and n2
    for i in range(1, min(n1, n2) + 1):
        # Check if both numbers are divisible by the current number
        if n1 % i == 0 and n2 % i == 0:
            # Add the current divisor to the sum
            sum_divisors += i
    
    # Return the sum of common divisors
    return sum_divisors
