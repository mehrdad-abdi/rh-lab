def catalan_number(n):
    """
    Returns the nth Catalan number.
    
    :param n: integer representing the position of the Catalan number
    :return: integer representing the nth Catalan number
    """
    catalan = [0] * (n + 1)
    catalan[0] = 1
    catalan[1] = 1
    
    for i in range(2, n + 1):
        catalan[i] = 0
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - j - 1]
    
    return catalan[n]

# Test cases to verify the correctness of the function
assert catalan_number(10)==16796
assert catalan_number(9)==4862
assert catalan_number(7)==429
