def bell_number(n):
    # Initialize the Bell number array
    bell = [0] * (n + 1)
    bell[0] = 1  # The first Bell number is 1
    
    # Calculate the Bell numbers using dynamic programming
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += bell[j] * bell[i - j - 1]
    
    return bell[n]
