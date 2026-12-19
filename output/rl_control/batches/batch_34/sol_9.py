def sum(a, b):
    # Initialize sum of common divisors
    common_divisor_sum = 0
    
    # Loop through all numbers from 1 to the minimum of a and b
    for i in range(1, min(a, b) + 1):
        # Check if both a and b are divisible by i
        if a % i == 0 and b % i == 0:
            common_divisor_sum += i
    
    return common_divisor_sum
