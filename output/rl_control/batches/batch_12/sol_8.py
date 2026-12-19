def bell_number(n):
    # Initialize a 2D array to store bell numbers
    bell = [[0] * (n + 1) for _ in range(n + 1)]
    
    # Base case: b0 = 1
    bell[0][0] = 1
    
    # Calculate bell numbers using the recurrence relation
    for i in range(1, n + 1):
        for j in range(i + 1):
            if j == 0:
                bell[i][j] = 0
            elif j == i:
                bell[i][j] = 1
            else:
                bell[i][j] = bell[i - 1][j - 1] + bell[i - 1][j]
    
    # The last element of the last row gives the nth bell number
    return bell[n][n]
