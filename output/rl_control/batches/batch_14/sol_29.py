def count_divisors(n):
    # Initialize count to 0
    count = 0
    
    # Loop through all numbers from 1 to n
    for i in range(1, n + 1):
        # If n is divisible by i, increment count
        if n % i == 0:
            count += 1
            
    # Check if count is even
    return count % 2 == 0
