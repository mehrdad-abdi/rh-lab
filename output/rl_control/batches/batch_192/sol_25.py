import math

def bell_number(n):
    if n == 0:
        return 1
    else:
        b = [0] * (n + 1)
        b[0] = 1
        for i in range(1, n + 1):
            b[i] = 0
            for j in range(i):
                b[i] += b[j] * math.comb(i - 1, j)
        return b[n]

# Check function to verify the correctness of the solution
def check_bell_number():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All checks passed.")

check_bell_number()
