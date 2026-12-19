from math import factorial

def bell_number(n):
    b = [[0] * (n+1) for _ in range(n+1)]
    b[0][0] = 1
    for i in range(1, n+1):
        for j in range(i+1):
            if j == 0:
                b[i][j] = 1
            else:
                b[i][j] = b[i-1][j] + b[i-1][j-1]
    return b[n][0]
