def bell_number(n):
    # Initialize the Bell number array
    bell = [0] * (n + 1)
    bell[0] = 1
    
    # Calculate Bell numbers up to n
    for i in range(1, n + 1):
        bell[i] = sum(bell[j - 1] * math.comb(i - 1, j - 1) for j in range(1, i + 1))
    
    return bell[n]
