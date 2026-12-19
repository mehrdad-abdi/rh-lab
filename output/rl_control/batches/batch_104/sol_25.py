def catalan_number(n):
    if n <= 1:
        return 1
    catalan = [0] * (n + 1)
    catalan[0] = catalan[1] = 1
    for i in range(2, n + 1):
        catalan[i] = 0
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - j - 1]
    return catalan[n]

# Check function with provided data points
def check_solution():
    assert catalan_number(10) == 16796
    assert catalan_number(9) == 4862
    assert catalan_number(7) == 429
    print("All tests passed!")

check_solution()
