def bell_number(n):
    # Initialize an array to store Bell numbers
    bell = [0] * (n + 1)
    bell[0] = 1
    # Calculate Bell numbers iteratively
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    return bell[n]
