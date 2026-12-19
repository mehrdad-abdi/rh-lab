def catalan_number(n):
    """
    Calculate the nth Catalan number using dynamic programming.
    
    Args:
    n (int): The position in the Catalan number sequence.
    
    Returns:
    int: The nth Catalan number.
    """
    if n == 0 or n == 1:
        return 1
    catalan_numbers = [0] * (n + 1)
    catalan_numbers[0], catalan_numbers[1] = 1, 1
    for i in range(2, n + 1):
        catalan_numbers[i] = 0
        for j in range(i):
            catalan_numbers[i] += catalan_numbers[j] * catalan_numbers[i - j - 1]
    return catalan_numbers[n]

# Check function to verify the correctness of the solution
def check_catalan_number():
    test_cases = [(10, 16796), (9, 4862), (7, 429)]
    for n, expected in test_cases:
        result = catalan_number(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

check_catalan_number()
