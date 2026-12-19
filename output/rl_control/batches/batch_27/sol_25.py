def bell_number(n):
    # Initialize a 2D array to store Bell numbers
    bell = [[0 for _ in range(n + 1)] for _ in range(n + 1)]
    
    # Base case: There's one way to partition a set with 0 elements
    bell[0][0] = 1
    
    # Calculate Bell numbers using the recursive formula
    for i in range(1, n + 1):
        for j in range(i + 1):
            bell[i][j] = bell[i - 1][j - 1] + bell[i - 1][j]
    
    # The nth Bell number is in the (n+1)th row of the array
    return bell[n][n]
