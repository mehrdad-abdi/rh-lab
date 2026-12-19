def catalan_number(n):
    """
    Calculate the nth Catalan number using a dynamic programming approach.
    
    Args:
    n (int): The position in the Catalan sequence.
    
    Returns:
    int: The nth Catalan number.
    """
    # Base cases
    if n == 0 or n == 1:
        return 1
    
    # Initialize a list to store the Catalan numbers
    catalan = [0] * (n + 1)
    catalan[0], catalan[1] = 1, 1
    
    # Fill the Catalan numbers using the recurrence relation
    for i in range(2, n + 1):
        catalan[i] = 0
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - j - 1]
    
    return catalan[n]

# Check function to verify the correctness of the solution
def check_catalan_numbers():
    test_cases = [(10, 16796), (9, 4862), (7, 429)]
    all_passed = True
    for n, expected in test_cases:
        result = catalan_number(n)
        if result != expected:
            print(f"Test failed for n={n}. Expected {expected}, got {result}")
            all_passed = False
    if all_passed:
        print("All test cases passed!")

# Run the check function
check_catalan_numbers()
