def sum(a, b):
    # Initialize the sum of common divisors to zero
    sum_divisors = 0
    
    # Iterate through all possible divisors up to the minimum of a and b
    for i in range(1, min(a, b) + 1):
        # If i is a divisor of both a and b, add it to the sum
        if a % i == 0 and b % i == 0:
            sum_divisors += i
            
    return sum_divisors
