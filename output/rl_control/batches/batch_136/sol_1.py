import math

def bell_number(n):
    # Initialize the Bell number array
    bell = [0] * (n + 1)
    bell[0] = 1  # The 0th Bell number is 1
    
    # Calculate Bell numbers using the recurrence relation
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    
    return bell[n]

# Test cases
assert bell_number(2) == 2
assert bell_number(10) == 115975
assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
