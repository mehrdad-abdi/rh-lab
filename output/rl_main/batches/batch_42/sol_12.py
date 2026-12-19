def catalan_number(n):
    if n < 0:
        return 0
    if n == 0 or n == 1:
        return 1
    catalans = [0] * (n + 1)
    catalans[0], catalans[1] = 1, 1
    for i in range(2, n + 1):
        for j in range(i):
            catalans[i] += catalans[j] * catalans[i - j - 1]
    return catalans[n]
