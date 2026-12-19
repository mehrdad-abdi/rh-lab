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

# Check function to verify the correctness of the solution
def check_catalan_numbers():
    assert catalan_number(10) == 16796
    assert catalan_number(9) == 4862
    assert catalan_number(7) == 429
    print("All test cases passed!")

check_catalan_numbers()
