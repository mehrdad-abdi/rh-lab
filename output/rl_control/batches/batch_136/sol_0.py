import math

def bell_number(n):
    # Initialize the first Bell number
    bell_numbers = [0] * (n + 1)
    bell_numbers[0] = 1
    
    # Calculate the Bell numbers iteratively
    for i in range(1, n + 1):
        bell_numbers[i] = 0
        for j in range(i):
            bell_numbers[i] += bell_numbers[j] * math.comb(i - 1, j)
    
    return bell_numbers[n]

# Check function to verify the correctness of the solution
def check_bell_number():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        assert bell_number(n) == expected, f"Failed for n={n}"
    print("All test cases passed!")

# Run the check function
check_bell_number()
