def find_solution(a, b, n):
    for x in range(n // a + 1):
        y = (n - a * x) // b
        if y * b == n - a * x:
            return x, y
    return None

# Check function to verify the correctness of the solution
def check_solution():
    assert find_solution(2, 3, 7) == (2, 1)
    assert find_solution(4, 2, 7) == None
    assert find_solution(1, 13, 17) == (4, 1)
    print("All tests passed!")

check_solution()
