import math

def bell_number(n):
    # Initialize a 2D array to store the Bell numbers
    bell = [[0 for _ in range(n+1)] for _ in range(n+1)]
    
    # Base case: There is one way to partition an empty set
    bell[0][0] = 1
    
    # Calculate the Bell numbers iteratively
    for i in range(1, n+1):
        for j in range(i+1):
            bell[i][j] = bell[i-1][j] + (i-1) * bell[i-1][j-1]
    
    # The result is stored in bell[n][n]
    return bell[n][n]
