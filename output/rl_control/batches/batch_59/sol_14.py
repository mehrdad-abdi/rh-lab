from math import factorial

def bell_number(n):
    # Bell numbers are defined as B(n) = sum(k * B(n-k) for k in range(n+1))
    # Base case: B(0) = 1
    if n == 0:
        return 1
    bell = [0] * (n+1)
    bell[0] = 1
    for i in range(1, n+1):
        bell[i] = sum(bell[k] * factorial(i-k) for k in range(i+1))
    return bell[n]

# Check function to verify the correctness of the solution
def check_bell_number():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        result = bell_number(n)
        assert result == expected, f"bell_number({n}) = {result}, expected {expected}"
    print("All test cases passed!")

# Run the check function
check_bell_number()
