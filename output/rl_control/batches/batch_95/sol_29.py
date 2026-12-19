def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_cubes = sum([i**3 for i in range(1, n+1)])
    # Calculate the sum of the first n natural numbers
    sum_natural = n * (n + 1) // 2
    # Calculate the difference
    difference = sum_cubes - sum_natural
    return difference

# Check function to verify the correctness of the solution
def check_solution():
    assert difference(3) == 30, "Test case 1 failed"
    assert difference(5) == 210, "Test case 2 failed"
    assert difference(2) == 6, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
