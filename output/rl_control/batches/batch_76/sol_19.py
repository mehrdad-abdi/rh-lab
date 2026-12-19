def catalan_number(n):
    """
    Calculate the nth Catalan number.
    
    Args:
    n (int): The position in the Catalan sequence.
    
    Returns:
    int: The nth Catalan number.
    """
    if n == 0 or n == 1:
        return 1
    catalan = [0] * (n + 1)
    catalan[0] = catalan[1] = 1
    for i in range(2, n + 1):
        catalan[i] = 0
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - j - 1]
    return catalan[n]

# Check function to verify the correctness of the generated function
def check_catalan_numbers():
    test_cases = [(10, 16796), (9, 4862), (7, 429)]
    for n, expected in test_cases:
        result = catalan_number(n)
        assert result == expected, f"Expected {expected}, got {result} for n={n}"
    print("All test cases passed!")

# Run the check function
check_catalan_numbers()
