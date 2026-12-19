def sum(a, b):
    # Initialize sum of common divisors
    common_sum = 0
    
    # Find the minimum of a and b
    min_num = min(a, b)
    
    # Iterate through all numbers from 1 to min_num
    for i in range(1, min_num + 1):
        # Check if both a and b are divisible by i
        if a % i == 0 and b % i == 0:
            # Add i to the sum of common divisors
            common_sum += i
    
    return common_sum
