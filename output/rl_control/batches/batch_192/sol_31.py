import math

def bell_number(n):
    # Initialize the Bell number array
    bell = [0] * (n + 1)
    bell[0] = 1  # The first Bell number is 1
    
    # Compute Bell numbers using the recurrence relation
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    
    return bell[n]

# Check function to verify the correctness of the solution
def check_bell_numbers():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        result = bell_number(n)
        assert result == expected, f"Failed for bell_number({n}). Expected {expected}, got {result}."
    print("All test cases passed!")

check_bell_numbers()
