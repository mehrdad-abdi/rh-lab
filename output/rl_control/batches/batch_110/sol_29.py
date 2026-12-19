def catalan_number(n):
    """
    Calculate the nth Catalan number using dynamic programming.
    
    Args:
    n (int): The position in the Catalan sequence.
    
    Returns:
    int: The nth Catalan number.
    """
    # Base cases
    if n <= 1:
        return 1
    
    # Initialize a list to store Catalan numbers
    catalan = [0] * (n + 1)
    catalan[0], catalan[1] = 1, 1
    
    # Fill the list using dynamic programming
    for i in range(2, n + 1):
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - j - 1]
    
    return catalan[n]

# Check function to verify the correctness of the solution
def check_catalan():
    test_cases = [(10, 16796), (9, 4862), (7, 429)]
    for n, expected in test_cases:
        result = catalan_number(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

# Run the check function
check_catalan()
