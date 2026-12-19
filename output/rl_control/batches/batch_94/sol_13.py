def sum(x, y):
    # Calculate the maximum possible divisor for both numbers
    max_divisor = min(x, y)
    
    # Initialize the sum of common divisors
    common_divisor_sum = 0
    
    # Iterate from 1 to the maximum divisor
    for i in range(1, max_divisor + 1):
        # Check if both numbers are divisible by the current divisor
        if x % i == 0 and y % i == 0:
            # Add the divisor to the sum
            common_divisor_sum += i
    
    return common_divisor_sum

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
