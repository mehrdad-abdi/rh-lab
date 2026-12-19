def sum(a, b):
    # Initialize the sum to 0
    result = 0
    # Loop through all numbers from 1 to the minimum of a and b
    for i in range(1, min(a, b) + 1):
        # If i is a divisor of both a and b, add it to the result
        if a % i == 0 and b % i == 0:
            result += i
    # Return the total sum of common divisors
    return result
