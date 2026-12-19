def bell_number(n):
    if n == 0:
        return 1
    if n == 1:
        return 1
    bell_numbers = [0] * (n + 1)
    bell_numbers[0] = 1
    bell_numbers[1] = 1
    for i in range(2, n + 1):
        bell_numbers[i] = 0
        for j in range(i):
            bell_numbers[i] += bell_numbers[j] * bell_numbers[i - j - 1]
    return bell_numbers[n]

# Test cases
assert bell_number(2) == 2
assert bell_number(10) == 115975
assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
