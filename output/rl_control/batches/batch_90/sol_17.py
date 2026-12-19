def find_solution(a, b, n):
    x = n // a
    y = n - a * x
    if y % b == 0:
        return (x, y // b)
    else:
        return None

# Test cases
assert find_solution(2, 3, 7) == (2, 1)
assert find_solution(4, 2, 7) == None
assert find_solution(1, 13, 17) == (4, 1)
