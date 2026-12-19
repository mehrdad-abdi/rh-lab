def sum(n1, n2):
    # Initialize the sum to 0
    total_sum = 0
    # Iterate through all numbers from 1 to the minimum of n1 and n2
    for i in range(1, min(n1, n2) + 1):
        # Check if i is a divisor of both n1 and n2
        if n1 % i == 0 and n2 % i == 0:
            # Add i to the total sum
            total_sum += i
    # Return the total sum of common divisors
    return total_sum
