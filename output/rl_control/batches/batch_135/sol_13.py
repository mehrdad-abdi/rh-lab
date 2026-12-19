def find_solution(a, b, n):
    for x in range(n // a + 1):
        if (n - a * x) % b == 0:
            return x, (n - a * x) // b
    return None

# Test cases
assert find_solution(2, 3, 7) == (2, 1)
assert find_solution(4, 2, 7) == None
assert find_solution(1, 13, 17) == (4, 1)
