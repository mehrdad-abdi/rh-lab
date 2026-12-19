def bell_number(n):
    # Base cases
    if n == 0:
        return 1
    elif n == 1:
        return 1
    else:
        # Recursive formula to calculate Bell number
        bell = [0] * (n + 1)
        bell[0] = 1
        bell[1] = 1
        
        for i in range(2, n + 1):
            bell[i] = bell[i - 1] + (i - 1) * bell[i - 2]
        
        return bell[n]
