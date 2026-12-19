def is_perfect_square(n):
    if n < 0:
        return False
    root = int(n**0.5)
    return root * root == n

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = {
        10: False,
        36: True,
        14: False,
        14*14: True,
        125: False,
        125*125: True,
    }
    
    for number, expected in test_cases.items():
        result = is_perfect_square(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
