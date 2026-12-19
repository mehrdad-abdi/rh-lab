def bell_number(n):
    # Initialize the Bell numbers array
    bell = [0] * (n + 1)
    bell[0] = 1
    
    # Calculate Bell numbers using the recurrence relation
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * bell[i - j - 1]
    
    return bell[n]
