def sum(n, m):
    # Initialize the sum of common divisors
    total_sum = 0
    
    # Iterate through all possible divisors up to the minimum of n and m
    for i in range(1, min(n, m) + 1):
        # Check if i is a divisor of both n and m
        if n % i == 0 and m % i == 0:
            total_sum += i
    
    return total_sum
