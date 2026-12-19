def count_divisors(n):
    """
    Check if the count of divisors of a given number is even.
    
    Args:
    n (int): The number to check.
    
    Returns:
    bool: True if the count of divisors is even, False otherwise.
    """
    count = 0
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            count += 1
            if i != n // i:
                count += 1
    return count % 2 == 0

# Check function to verify the correctness of the solution
def check():
    assert count_divisors(10) == False, "Test case 1 failed"
    assert count_divisors(100) == True, "Test case 2 failed"
    assert count_divisors(125) == True, "Test case 3 failed"
    print("All test cases passed!")

check()
