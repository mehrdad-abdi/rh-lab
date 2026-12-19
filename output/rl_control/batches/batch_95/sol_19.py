import math

def is_perfect_square(n):
    if n < 0:
        return False
    root = int(math.isqrt(n))
    return root * root == n

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        (10, False),
        (36, True),
        (14, False),
        (14*14, True),
        (125, False),
        (125*125, True)
    ]
    
    for n, expected in test_cases:
        result = is_perfect_square(n)
        assert result == expected, f"Failed for {n}: expected {expected}, got {result}"
    print("All test cases passed successfully.")

check_solution()
