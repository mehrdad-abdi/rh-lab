def sum(num1, num2):
    # Initialize the sum of common divisors
    common_divisor_sum = 0
    
    # Loop through all numbers from 1 to the minimum of num1 and num2
    for i in range(1, min(num1, num2) + 1):
        # Check if i is a divisor of both num1 and num2
        if num1 % i == 0 and num2 % i == 0:
            # Add i to the sum of common divisors
            common_divisor_sum += i
    
    return common_divisor_sum

# Test cases
assert sum(10, 15) == 6
assert sum(100, 150) == 93
assert sum(4, 6) == 3
