def catalan_number(n):
    Catalan = [0] * (n + 1)
    Catalan[0], Catalan[1] = 1, 1
    for i in range(2, n + 1):
        Catalan[i] = 0
        for j in range(i):
            Catalan[i] += Catalan[j] * Catalan[i - j - 1]
    return Catalan[n]
