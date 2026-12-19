def difference(n):
    sum_of_cubes = sum(i**3 for i in range(1, n+1))
    sum_of_numbers = sum(range(1, n+1))
    return sum_of_cubes - sum_of_numbers

# Check function to verify the correctness of the solution
def check_solution():
    assert difference(3) == 30, "Test case 1 failed"
    assert difference(5) == 210, "Test case 2 failed"
    assert difference(2) == 6, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
