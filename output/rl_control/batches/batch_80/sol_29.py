def sum(x, y):
    # Initialize the sum of common divisors
    common_divisor_sum = 0
    
    # Iterate through possible divisors from 1 to the minimum of x and y
    for i in range(1, min(x, y) + 1):
        # Check if i is a common divisor of both x and y
        if x % i == 0 and y % i == 0:
            common_divisor_sum += i
    
    # Return the sum of common divisors
    return common_divisor_sum

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
