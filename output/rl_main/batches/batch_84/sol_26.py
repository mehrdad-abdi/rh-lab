def catalan_number(n):
    C = [0] * (n+1)
    C[0] = C[1] = 1
    for i in range(2, n+1):
        for j in range(i):
            C[i] += C[j] * C[i-j-1]
    return C[n]
