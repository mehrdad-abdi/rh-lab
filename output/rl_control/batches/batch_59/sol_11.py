def bell_number(n):
    # Base cases
    if n == 0:
        return 1
    if n == 1:
        return 1
    if n == 2:
        return 2
    
    # Initialize the Bell numbers array
    bell = [0] * (n + 1)
    bell[0] = 1
    bell[1] = 1
    
    # Compute Bell numbers using the recursive relation
    for i in range(2, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * bell[i - j - 1]
    
    return bell[n]
