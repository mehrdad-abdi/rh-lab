def bell_number(n):
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j] * binomial_coefficient(i - 1, j - 1) for j in range(1, i + 1))
    return bell[n]

def binomial_coefficient(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return binomial_coefficient(n - 1, k - 1) + binomial_coefficient(n - 1, k)

# Check function to verify the correctness of the solution
def check_bell_numbers():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        result = bell_number(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed successfully.")

check_bell_numbers()
