def sum(a, b):
    # Initialize the sum to zero
    s = 0
    # Iterate through all numbers from 1 to the smaller of a and b
    for i in range(1, min(a, b) + 1):
        # Check if i is a divisor of both a and b
        if a % i == 0 and b % i == 0:
            # Add i to the sum
            s += i
    # Return the total sum of common divisors
    return s
