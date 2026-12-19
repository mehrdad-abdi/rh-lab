def sum(a, b):
    # Initialize sum to 0
    total_sum = 0
    
    # Iterate through possible divisors from 1 to the smaller of the two numbers
    for i in range(1, min(a, b) + 1):
        # Check if i is a divisor of both a and b
        if a % i == 0 and b % i == 0:
            # Add i to the total sum
            total_sum += i
    
    # Return the total sum of common divisors
    return total_sum
