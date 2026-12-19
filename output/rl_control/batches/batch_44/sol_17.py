def sum(n1, n2):
    # Initialize sum to 0
    total_sum = 0
    
    # Loop through all possible divisors
    for i in range(1, min(n1, n2) + 1):
        # If i is a divisor of both n1 and n2, add it to the total_sum
        if n1 % i == 0 and n2 % i == 0:
            total_sum += i
            
    return total_sum
