def bell_number(n):
    # Base cases
    if n == 0:
        return 1
    if n == 1:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    bell[1] = 1
    
    # Calculate Bell numbers
    for i in range(2, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * bell[i - j - 1]
    
    return bell[n]

# Check function to verify the correctness
def check_bell_number():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All tests passed!")

# Run the check function
check_bell_number()
