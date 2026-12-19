def sum(n1, n2):
    # Initialize sum to 0
    common_divisor_sum = 0
    
    # Iterate through all numbers from 1 to the minimum of n1 and n2
    for i in range(1, min(n1, n2) + 1):
        # Check if i is a common divisor of both n1 and n2
        if n1 % i == 0 and n2 % i == 0:
            # Add the common divisor to the sum
            common_divisor_sum += i
    
    # Return the sum of common divisors
    return common_divisor_sum

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
