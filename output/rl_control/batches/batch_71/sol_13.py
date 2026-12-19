from math import factorial

def bell_number(n):
    # Initialize the first few Bell numbers
    if n == 0:
        return 1
    elif n == 1:
        return 1
    else:
        b = [1, 1]  # Bell numbers for n = 0 and 1
        for i in range(2, n + 1):
            b.append(sum(b[j] * factorial(i - j) for j in range(i)))
        return b[-1]

# Check function to verify the correctness of the solution
def check_bell_number():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All tests passed!")

# Run the check function
check_bell_number()
